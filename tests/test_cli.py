"""Tests for the read-only ``kiwoom`` CLI. All HTTP is mocked."""

from __future__ import annotations

import csv
import io
import json
import re
import subprocess
import sys

import pytest

from kiwoom_client import cli, spec
from kiwoom_client.mcp.tools import GUARDED_MODULES

MOCK = "https://mockapi.kiwoom.com"
LIVE = "https://api.kiwoom.com"


@pytest.fixture(autouse=True)
def _creds(monkeypatch):
    monkeypatch.setenv("KIWOOM_APP_KEY", "k")
    monkeypatch.setenv("KIWOOM_APP_SECRET", "s")
    monkeypatch.setenv("KIWOOM_IS_MOCK", "true")


def _token(httpx_mock, base=MOCK):
    httpx_mock.add_response(url=f"{base}/oauth2/token", json={"token": "t", "expires_in": 3600})


def _api_ids(httpx_mock):
    return [r.headers.get("api-id") for r in httpx_mock.get_requests() if r.headers.get("api-id")]


BASIC = {
    "return_code": 0, "stk_cd": "005930", "stk_nm": "삼성전자", "cur_prc": "-70500",
    "flu_rt": "-1.23", "trde_qty": "12345678", "open_pric": "+71000", "high_pric": "+71500",
    "low_pric": "-70100",
}


class TestQuote:
    def test_by_code(self, httpx_mock, capsys):
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/stkinfo", json=BASIC)
        assert cli.main(["quote", "005930"]) == 0
        out = capsys.readouterr().out
        assert "삼성전자 (005930)" in out
        assert "70,500" in out and "-1.23%" in out and "12,345,678" in out
        body = json.loads(httpx_mock.get_requests()[-1].content)
        assert body == {"stk_cd": "005930"}

    def test_by_name_resolves_with_ka10099(self, httpx_mock, capsys):
        _token(httpx_mock)
        listing = {"return_code": 0, "list": [{"code": "005930", "name": "삼성전자"}]}

        def respond(request):
            import httpx

            api_id = request.headers["api-id"]
            return httpx.Response(200, json=listing if api_id == "ka10099" else BASIC)

        httpx_mock.add_callback(respond, url=f"{MOCK}/api/dostk/stkinfo", is_reusable=True)
        assert cli.main(["quote", "삼성전자"]) == 0
        assert _api_ids(httpx_mock) == ["ka10099", "ka10099", "ka10001"]

    def test_json(self, httpx_mock, capsys):
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/stkinfo", json=BASIC)
        assert cli.main(["quote", "005930", "--json"]) == 0
        assert json.loads(capsys.readouterr().out)["stk_nm"] == "삼성전자"

    def test_global_options_before_subcommand(self, httpx_mock, capsys, monkeypatch):
        monkeypatch.delenv("KIWOOM_IS_MOCK")
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/stkinfo", json=BASIC)
        assert cli.main(["--mock", "--json", "quote", "005930"]) == 0
        assert json.loads(capsys.readouterr().out)["stk_cd"] == "005930"

    def test_live_flag(self, httpx_mock, capsys):
        _token(httpx_mock, LIVE)
        httpx_mock.add_response(url=f"{LIVE}/api/dostk/stkinfo", json=BASIC)
        assert cli.main(["quote", "005930", "--live"]) == 0


CHART_DAILY = {"return_code": 0, "stk_cd": "005930", "stk_dt_pole_chart_qry": [
    {"dt": "20260327", "open_pric": "70000", "high_pric": "71000", "low_pric": "69900",
     "cur_prc": "70500", "trde_qty": "1200"},
    {"dt": "20260326", "open_pric": "69000", "high_pric": "70100", "low_pric": "68900",
     "cur_prc": "70000", "trde_qty": "1000"},
]}


class TestChart:

    def test_daily_default(self, httpx_mock, capsys):
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/chart", json=CHART_DAILY)
        assert cli.main(["chart", "005930", "--date", "20260327", "-n", "5"]) == 0
        out = capsys.readouterr().out.splitlines()
        assert out[0] == "005930 daily"
        assert "20260326" in out[2] and "20260327" in out[3]  # oldest first
        request = httpx_mock.get_requests()[-1]
        assert request.headers["api-id"] == "ka10081"
        assert json.loads(request.content) == {
            "stk_cd": "005930", "upd_stkpc_tp": "1", "base_dt": "20260327",
        }

    @pytest.mark.parametrize(
        ("flag", "api_id"),
        [("--weekly", "ka10082"), ("--monthly", "ka10083"), ("--yearly", "ka10094")],
    )
    def test_period_flags(self, httpx_mock, capsys, flag, api_id):
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/chart", json={"return_code": 0})
        assert cli.main(["chart", "005930", flag]) == 0
        assert _api_ids(httpx_mock) == [api_id]

    def test_minute(self, httpx_mock, capsys):
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/chart", json={
            "return_code": 0, "stk_min_pole_chart_qry": [
                {"cntr_tm": "20260327090100", "open_pric": "-70100", "high_pric": "+70250",
                 "low_pric": "-70050", "cur_prc": "+70200", "trde_qty": "50"}]})
        assert cli.main(["chart", "005930", "--minute", "--scope", "5", "--raw-price"]) == 0
        out = capsys.readouterr().out
        assert "20260327090100" in out and "-70" not in out
        request = httpx_mock.get_requests()[-1]
        assert request.headers["api-id"] == "ka10080"
        assert json.loads(request.content) == {
            "stk_cd": "005930", "upd_stkpc_tp": "0", "tic_scope": "5",
        }

    def test_tick(self, httpx_mock, capsys):
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/chart", json={"return_code": 0})
        assert cli.main(["chart", "005930", "--tick"]) == 0
        assert _api_ids(httpx_mock) == ["ka10079"]


class TestBalance:
    def test_balance(self, httpx_mock, capsys):
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/acnt", json={
            "return_code": 0, "tot_pur_amt": "000000001000000", "tot_evlt_amt": "000000001050000",
            "tot_evlt_pl": "000000000050000", "tot_prft_rt": "5.00",
            "prsm_dpst_aset_amt": "000000002000000",
            "acnt_evlt_remn_indv_tot": [
                {"stk_cd": "A005930", "stk_nm": "삼성전자", "rmnd_qty": "000000000000010",
                 "pur_pric": "000000000070000", "cur_prc": "000000065000",
                 "evltv_prft": "-00000000050000", "prft_rt": "-7.14"},
            ],
        })
        assert cli.main(["balance"]) == 0
        out = capsys.readouterr().out
        assert "1,050,000" in out and "+50,000" in out and "+5.00%" in out
        assert "005930" in out and "A005930" not in out
        assert "-50,000" in out and "-7.14" in out
        request = httpx_mock.get_requests()[-1]
        assert request.headers["api-id"] == "kt00018"
        assert json.loads(request.content) == {"qry_tp": "1", "dmst_stex_tp": "KRX"}

    def test_empty_balance(self, httpx_mock, capsys):
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/acnt", json={"return_code": 0})
        assert cli.main(["balance"]) == 0
        assert "보유 종목 없음" in capsys.readouterr().out


class TestFindAndEndpoints:
    def test_find(self, httpx_mock, capsys):
        _token(httpx_mock)
        httpx_mock.add_response(
            url=f"{MOCK}/api/dostk/stkinfo",
            json={"return_code": 0, "list": [
                {"code": "000660", "name": "SK하이닉스", "marketName": "거래소"}]},
            is_reusable=True,
        )
        assert cli.main(["find", "하이닉스"]) == 0
        assert "000660" in capsys.readouterr().out

    def test_endpoints_needs_no_credentials(self, monkeypatch, capsys):
        monkeypatch.delenv("KIWOOM_APP_KEY")
        assert cli.main(["endpoints", "ka10081"]) == 0
        out = capsys.readouterr().out
        assert "api.chart.stock_daily_chart" in out

    def test_endpoints_json(self, capsys):
        assert cli.main(["endpoints", "--json"]) == 0
        rows = json.loads(capsys.readouterr().out)
        assert len(rows) > 150
        assert {"api_id", "method", "name"} <= set(rows[0])

    def test_endpoints_no_match(self, capsys):
        assert cli.main(["endpoints", "zzz-nothing"]) == 0
        assert "없습니다" in capsys.readouterr().out


class TestSafety:
    def test_no_order_or_logout_subcommand(self):
        # Adding a subcommand means extending this set on purpose. ``call`` is the only
        # generic one, and TestCallRefusal pins that it cannot reach an order or logout.
        parser = cli.build_parser()
        sub = next(a for a in parser._actions if a.dest == "command")
        # ``profiles`` only edits the local profiles file (no client, no request).
        assert set(sub.choices) == {"quote", "chart", "balance", "find", "endpoints",
                                    "call", "completion", "profiles"}

    def test_missing_credentials_is_a_clean_error(self, monkeypatch, capsys):
        monkeypatch.delenv("KIWOOM_APP_KEY")
        assert cli.main(["quote", "005930"]) == 1
        assert "KIWOOM_APP_KEY" in capsys.readouterr().err

    def test_api_error_is_a_clean_error(self, httpx_mock, capsys):
        _token(httpx_mock)
        httpx_mock.add_response(
            url=f"{MOCK}/api/dostk/stkinfo",
            json={"return_code": 1, "return_msg": "[1902:종목 정보가 없습니다]"},
        )
        assert cli.main(["quote", "999999"]) == 1
        assert "1902" in capsys.readouterr().err

    def test_mock_and_live_are_exclusive(self):
        with pytest.raises(SystemExit):
            cli.main(["quote", "005930", "--mock", "--live"])


def test_python_dash_m_help():
    result = subprocess.run(
        [sys.executable, "-m", "kiwoom_client", "--help"], capture_output=True, text=True,
        check=False,
    )
    assert result.returncode == 0
    assert "quote" in result.stdout and "endpoints" in result.stdout


# --- kiwoom call -----------------------------------------------------------------

DAILY_ARGS = ["stk_cd=005930", "base_dt=20260327", "upd_stkpc_tp=1"]

# Catalog TR names that mark a state change: an order (매수/매도/정정/취소 주문),
# a request (신청 — 환전 신청), a token issue (발급) or revocation (폐기).
_MUTATING_NAME = re.compile(r"(매수|매도|정정|취소)\s*주문|신청|발급|폐기")
_ORDER_URL = re.compile(r"/(?:crd)?ordr$")


def _mutating_trs():
    """State-changing REST TRs, computed from the catalog — not a hand-kept list.

    Every TR of a module the MCP server guards (order, credit_order), every TR sent to an
    order URL (/ordr, /crdordr — US orders included) except the orderable-quantity query
    ust31490, every TR whose name says order/request/issue/revoke (환전 신청 ust31302,
    토큰 발급 au10001, 토큰 폐기 au10002), and every auth TR.
    """
    index = spec.endpoint_index()
    guarded = {a for (m, _), a in index.items() if m in GUARDED_MODULES}
    out = set(guarded)
    for api_id in spec.api_ids():
        tr = spec.get(api_id)
        if tr.transport != "rest":
            continue
        if (_ORDER_URL.search(tr.url) and api_id != "ust31490") or _MUTATING_NAME.search(tr.name):
            out.add(api_id)
        if api_id.startswith("au"):
            out.add(api_id)
    return sorted(out)


MUTATING = _mutating_trs()


def _allowed():
    return sorted((m, n, a) for (m, n), a in spec.endpoint_index().items()
                  if cli._read_only(m, n, a))


@pytest.fixture
def no_client(monkeypatch):
    """Fail the test if a refused call ever builds a client (so no token, no request)."""
    from kiwoom_client import KiwoomAPI

    def boom(*args, **kwargs):
        raise AssertionError("a client was built for a refused call")

    monkeypatch.setattr(KiwoomAPI, "from_env", classmethod(boom))
    monkeypatch.setattr(KiwoomAPI, "demo", classmethod(boom))


class TestCallRefusal:
    def test_the_computed_list_covers_the_known_mutators(self):
        # Sanity check on the catalog-derived list itself.
        expected = {"kt10000", "kt10001", "kt10002", "kt10003", "kt10006", "kt10007",
                    "kt10008", "kt10009", "kt50000", "kt50001", "kt50002", "kt50003",
                    "ust20000", "ust20001", "ust20002", "ust20003", "ust31302",
                    "au10001", "au10002"}
        assert expected <= set(MUTATING)
        assert "ust31490" not in MUTATING

    @pytest.mark.parametrize("api_id", MUTATING)
    @pytest.mark.parametrize("server", [[], ["--demo"], ["--live"], ["--mock"]])
    def test_every_mutating_tr_is_refused_by_api_id(self, api_id, server, no_client,
                                                     httpx_mock, capsys):
        assert cli.main([*server, "call", api_id, "stk_cd=005930"]) == 1
        err = capsys.readouterr().err
        assert api_id in err and ("거부" in err or "부를 수 없습니다" in err)
        assert httpx_mock.get_requests() == []

    @pytest.mark.parametrize(
        "target", sorted(f"{m}.{n}" for (m, n), a in spec.endpoint_index().items()
                         if a in MUTATING))
    def test_every_mutating_method_is_refused_by_name(self, target, no_client, httpx_mock,
                                                       capsys):
        assert cli.main(["--demo", "call", target]) == 1
        assert "거부" in capsys.readouterr().err
        assert httpx_mock.get_requests() == []

    @pytest.mark.parametrize("api_id", MUTATING)
    def test_help_of_a_mutating_tr_is_refused_too(self, api_id, no_client, capsys):
        assert cli.main(["call", api_id, "--help"]) == 1

    def test_allowlist_holds_nothing_that_looks_mutating(self):
        allowed = _allowed()
        assert len(allowed) > 250
        offenders = [(m, n, a, spec.get(a).name) for m, n, a in allowed
                     if a in MUTATING or _MUTATING_NAME.search(spec.get(a).name)]
        assert offenders == []

    def test_everything_outside_the_allowlist_is_refused(self):
        # Fail closed: every catalog id (REST, WebSocket, unwrapped) that is not allowed raises.
        allowed_ids = {a for _, _, a in _allowed()}
        for api_id in spec.api_ids():
            if api_id in allowed_ids:
                continue
            with pytest.raises(cli.CallRefused):
                cli.call_target(api_id)

    def test_new_modules_are_refused_until_allowlisted(self):
        from kiwoom_client._registry import REST_MODULE_PATHS

        unlisted = set(REST_MODULE_PATHS) - cli.READ_ONLY_MODULES
        assert unlisted == {"order", "credit_order", "us.order", "us.currency_exchange"}
        assert not cli._read_only("future_module", "anything", "ka10001")

    def test_order_url_is_refused_even_inside_an_allowlisted_module(self):
        assert not cli._read_only("account", "pretend_order", "kt10000")

    def test_read_only_exceptions_inside_mutating_modules(self):
        assert cli.call_target("us.order.orderable_quantity")[2] == "ust31490"
        assert cli.call_target("ust31300")[:2] == ("us.currency_exchange",
                                                    "estimated_exchange_amount")
        assert cli.call_target("api.us.currency_exchange.exchange_rate()")[2] == "ust31301"

    def test_unknown_target(self, capsys):
        assert cli.main(["call", "zz99999"]) == 1
        assert cli.main(["call", "chart.no_such_method"]) == 1
        assert "kiwoom endpoints" in capsys.readouterr().err


class TestCall:
    def test_by_api_id_validates_and_sends(self, httpx_mock, capsys):
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/chart", json=CHART_DAILY)
        assert cli.main(["call", "ka10081", *DAILY_ARGS, "--json"]) == 0
        assert json.loads(capsys.readouterr().out)["stk_cd"] == "005930"
        request = httpx_mock.get_requests()[-1]
        assert request.headers["api-id"] == "ka10081"
        assert json.loads(request.content) == {
            "stk_cd": "005930", "base_dt": "20260327", "upd_stkpc_tp": "1"}

    def test_by_method_name(self, httpx_mock, capsys):
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/chart", json=CHART_DAILY)
        assert cli.main(["call", "chart.stock_daily_chart", *DAILY_ARGS]) == 0
        assert _api_ids(httpx_mock) == ["ka10081"]

    def test_bad_fields_fail_before_any_request(self, no_client, httpx_mock, capsys):
        assert cli.main(["call", "ka10081", "stk_cd=005930", "bse_dt=1"]) == 1
        err = capsys.readouterr().err
        assert "bse_dt" in err and "base_dt" in err and "kiwoom call ka10081 --help" in err
        assert httpx_mock.get_requests() == []

    @pytest.mark.parametrize("item", ["stk_cd", "=1", "stk_cd=1 stk_cd=2"])
    def test_malformed_items(self, item, no_client, capsys):
        assert cli.main(["call", "ka10001", *item.split()]) == 1

    @pytest.mark.parametrize("spelling", ["from", "from_"])
    def test_reserved_word_field(self, spelling):
        # ``from`` is a Python keyword; both spellings are sent as ``from``.
        body = cli._call_body("usa21670", [f"{spelling}=20261101", "to=20261130"])
        assert body == {"from": "20261101", "to": "20261130"}

    def test_help_shows_the_spec(self, no_client, capsys):
        assert cli.main(["call", "ka10081", "--help"]) == 0
        out = capsys.readouterr().out
        assert out.startswith("kiwoom call ka10081 stk_cd=... base_dt=... upd_stkpc_tp=...")
        assert spec.describe("ka10081") in out

    def test_help_without_target(self, no_client, capsys):
        assert cli.main(["call", "--help"]) == 0
        assert "KEY=VALUE" in capsys.readouterr().out

    def test_missing_target(self, no_client, capsys):
        assert cli.main(["call"]) == 1

    def test_all_pages_with_request_all(self, httpx_mock, capsys):
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/chart", json=CHART_DAILY,
                                headers={"cont-yn": "Y", "next-key": "k2"})
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/chart", json=CHART_DAILY)
        assert cli.main(["call", "ka10081", *DAILY_ARGS, "--all", "--format", "jsonl"]) == 0
        lines = capsys.readouterr().out.splitlines()
        assert len(lines) == 4 and json.loads(lines[0])["dt"] == "20260327"
        second = httpx_mock.get_requests()[-1]
        assert second.headers["cont-yn"] == "Y" and second.headers["next-key"] == "k2"

    def test_max_pages_implies_all(self, httpx_mock, capsys):
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/chart", json=CHART_DAILY,
                                headers={"cont-yn": "Y", "next-key": "k2"})
        assert cli.main(["call", "ka10081", *DAILY_ARGS, "--max-pages", "1",
                         "--format", "csv"]) == 0
        assert len(capsys.readouterr().out.splitlines()) == 3  # header + 2 rows
        assert _api_ids(httpx_mock) == ["ka10081"]

    def test_max_pages_must_be_positive(self):
        with pytest.raises(SystemExit):
            cli.main(["call", "ka10081", "--max-pages", "0"])


class TestCallDemo:
    def test_domestic(self, monkeypatch, capsys):
        monkeypatch.delenv("KIWOOM_APP_KEY")
        assert cli.main(["--demo", "call", "ka10081", *DAILY_ARGS]) == 0
        out = capsys.readouterr().out
        assert out.splitlines()[0] == cli.DEMO_BANNER
        assert "open_pric" in out

    def test_us(self, monkeypatch, capsys):
        monkeypatch.delenv("KIWOOM_APP_KEY")
        assert cli.main(["--demo", "call", "us.chart.daily_chart", "stex_tp=ND",
                         "--format", "json"]) == 0
        captured = capsys.readouterr()
        assert json.loads(captured.out)["return_code"] == 0
        assert cli.DEMO_BANNER in captured.err

    def test_all_pages(self, capsys):
        assert cli.main(["--demo", "call", "ka10081", *DAILY_ARGS, "--max-pages", "2",
                         "--format", "jsonl"]) == 0
        lines = capsys.readouterr().out.splitlines()
        assert len(lines) > 1 and all(json.loads(line)["dt"] for line in lines)

    def test_validation_is_on_in_demo(self, capsys):
        assert cli.main(["--demo", "call", "ka10081", "stk_cd=005930"]) == 1
        assert "base_dt" in capsys.readouterr().err


class TestFormats:
    def _quote(self, httpx_mock):
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/stkinfo", json=BASIC)

    def test_json_alias(self, httpx_mock, capsys):
        self._quote(httpx_mock)
        assert cli.main(["quote", "005930", "--format", "json"]) == 0
        assert json.loads(capsys.readouterr().out).items() >= BASIC.items()

    def test_json_conflicts_with_another_format(self, capsys):
        assert cli.main(["--json", "quote", "005930", "--format", "csv"]) == 1
        assert "--json" in capsys.readouterr().err

    def test_scalar_response_as_csv_and_jsonl(self, httpx_mock, capsys):
        self._quote(httpx_mock)
        assert cli.main(["quote", "005930", "--format", "csv"]) == 0
        rows = list(csv.DictReader(io.StringIO(capsys.readouterr().out)))
        assert rows[0]["stk_nm"] == "삼성전자" and rows[0]["cur_prc"] == "-70500"

    def test_records_as_csv(self, httpx_mock, capsys):
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/chart", json=CHART_DAILY)
        assert cli.main(["call", "ka10081", *DAILY_ARGS, "--format", "csv"]) == 0
        rows = list(csv.DictReader(io.StringIO(capsys.readouterr().out)))
        assert [r["dt"] for r in rows] == ["20260327", "20260326"]

    def test_endpoints_jsonl(self, capsys):
        assert cli.main(["endpoints", "ka10081", "--format", "jsonl"]) == 0
        rows = [json.loads(line) for line in capsys.readouterr().out.splitlines()]
        assert rows == [{"api_id": "ka10081", "method": "api.chart.stock_daily_chart",
                         "name": spec.get("ka10081").name}]

    def test_table_with_pandas(self, httpx_mock, capsys):
        pytest.importorskip("pandas")
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/chart", json=CHART_DAILY)
        assert cli.main(["call", "ka10081", *DAILY_ARGS]) == 0
        out = capsys.readouterr().out
        assert "stk_cd" in out and "20260326" in out and "return_code" not in out

    def test_table_without_pandas(self, httpx_mock, capsys, monkeypatch):
        import kiwoom_client.parsing as parsing

        def no_pandas(*args, **kwargs):
            raise ImportError("pandas")

        monkeypatch.setattr(parsing, "to_dataframe", no_pandas)
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/chart", json=CHART_DAILY)
        assert cli.main(["call", "ka10081", *DAILY_ARGS]) == 0
        out = capsys.readouterr().out.splitlines()
        assert out[0].split() == ["field", "value"]
        header = next(line for line in out if line.split()[:1] == ["dt"])
        assert header.split()[:2] == ["dt", "open_pric"]

    def test_empty_response_table(self, httpx_mock, capsys):
        _token(httpx_mock)
        httpx_mock.add_response(url=f"{MOCK}/api/dostk/chart", json={"return_code": 0})
        assert cli.main(["call", "ka10081", *DAILY_ARGS]) == 0
        assert "표시할 값이 없습니다" in capsys.readouterr().out
