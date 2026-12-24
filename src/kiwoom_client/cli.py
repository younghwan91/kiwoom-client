"""``kiwoom`` — read-only command line for quick lookups.

::

    kiwoom quote 005930              # 현재가·등락률·거래량
    kiwoom quote 삼성전자 --mock     # 이름도 된다 (ka10099 로 코드 찾기)
    kiwoom chart 005930 --daily -n 10
    kiwoom chart 005930 --minute --scope 5
    kiwoom balance                   # 계좌평가잔고 (kt00018)
    kiwoom find 하이닉스
    kiwoom endpoints 체결            # 어떤 메서드가 어떤 TR 인지 (키 필요 없음)
    kiwoom call ka10081 stk_cd=005930 base_dt=20260327 upd_stkpc_tp=1   # 조회 TR 아무거나
    kiwoom call us.chart.daily_chart --help                           # 그 TR 의 필드 도움말
    kiwoom --json quote 005930       # 원 응답 JSON (= --format json)
    kiwoom call ka10099 mrkt_tp=0 --all --format csv                  # 연속조회 전부, CSV
    kiwoom --demo quote 삼성전자     # 키 없이 가상 데이터로 체험
    kiwoom --profile paper balance   # 이름 붙인 프로필의 키·서버로
    kiwoom profiles list             # 프로필 목록 (키는 출력하지 않음)
    eval "$(kiwoom completion bash)" # 셸 자동완성 (zsh·fish·powershell 도)

Credentials come from ``KIWOOM_APP_KEY`` / ``KIWOOM_APP_SECRET`` /
``KIWOOM_IS_MOCK`` (see :meth:`KiwoomAPI.from_env`), optionally from
``--env-file``. ``--mock`` / ``--live`` override ``KIWOOM_IS_MOCK``.

``--profile NAME`` takes the keys and the server from a named profile
(:mod:`kiwoom_client.profiles`) instead; ``--mock``/``--live`` and
``KIWOOM_IS_MOCK`` may then only agree with the profile. There is no default
profile. ``kiwoom profiles list|add|remove`` manages the profiles file and
never prints or stores a key.

``--demo`` needs no key and connects nowhere (:meth:`KiwoomAPI.demo`): the
prices are synthetic, and the first line of output says so. A key in the
environment is ignored, with a warning.

There is deliberately **no order command** and nothing that revokes a token:
every subcommand is a query. Orders belong in code you can review.

``kiwoom call`` reaches any REST TR the library wraps, but only through an
**allowlist** of read-only endpoint modules (:data:`READ_ONLY_MODULES`) plus
a few named read-only methods inside modules that also change state
(:data:`READ_ONLY_METHODS`). Everything else — domestic ``order`` /
``credit_order``, ``us.order`` buy/sell/modify/cancel, the currency exchange
request (ust31302), token issue/revoke (au10001/au10002), WebSocket TRs and any
module added later — is refused before a client, token or request exists.
An allowlist fails closed: a new state-changing module stays refused until
someone adds it here on purpose, where a denylist would let it through.
"""

from __future__ import annotations

import argparse
import csv
import json
import logging
import os
import re
import sys
from collections.abc import Callable, Mapping, Sequence
from datetime import datetime, timedelta, timezone
from typing import Any

import httpx

from kiwoom_client._completion import add_completion_command, complete_files, complete_words
from kiwoom_client._completion import render as render_completion
from kiwoom_client._console import tolerate_legacy_encoding
from kiwoom_client._errors import KiwoomError
from kiwoom_client.parsing import _unsigned_number, extract_records
from kiwoom_client.stocks import NAME_MARKETS

__all__ = ["READ_ONLY_METHODS", "READ_ONLY_MODULES", "CallRefused", "call_target", "main"]

#: A code with at least one digit; balances put an A/J/Q in front of it.
_CODE = re.compile(r"^[AJQ]?((?=.*\d)[0-9A-Z]{6}(?:_NX|_AL)?)$")

_CHART_KINDS = {
    "daily": "stock_daily_chart",
    "weekly": "stock_weekly_chart",
    "monthly": "stock_monthly_chart",
    "yearly": "stock_yearly_chart",
    "minute": "stock_minute_chart",
    "tick": "stock_tick_chart",
}


def _signed(value: Any) -> int | float | None:
    """Kiwoom numeric string -> number, keeping the sign (zero padding ok).

    Args:
        value: A raw field value such as ``"+00123"``, ``"-1.5"`` or
            ``"1,234"``.

    Returns:
        An ``int`` if the text is integral, else a ``float``; None for None,
        an empty or sign-only string, or anything unparseable.
    """
    if value is None:
        return None
    text = str(value).strip().replace(",", "")
    if not text or text in "+-":
        return None
    try:
        return int(text)
    except ValueError:
        try:
            return float(text)
        except ValueError:
            return None


def _fmt(value: Any, signed: bool = False) -> str:
    """Format a number for display with thousands separators.

    Args:
        value: A number, None, or anything else.
        signed: Always show the sign (``+1,234``).

    Returns:
        ``"-"`` for None, ``1,234`` for an int, ``1,234.50`` for a float, and
        ``str(value)`` for anything else.
    """
    if value is None:
        return "-"
    if isinstance(value, float):
        return f"{value:+,.2f}" if signed else f"{value:,.2f}"
    if isinstance(value, int):
        return f"{value:+,}" if signed else f"{value:,}"
    return str(value)


_NUMERIC_CELL = re.compile(r"^(?:[+-]?[\d,]+(?:\.\d+)?%?|-)$")


def _table(headers: Sequence[str], rows: Sequence[Sequence[str]]) -> str:
    """Plain-text table: numeric columns right-aligned, text left-aligned.

    A column counts as numeric when every row's cell looks like a number,
    a percentage or ``-``.

    Args:
        headers: Column titles.
        rows: Cell strings, one sequence per row, each as long as ``headers``.

    Returns:
        The header line and one line per row, columns separated by two
        spaces, trailing spaces stripped.
    """
    widths = [max(len(h), *(len(r[i]) for r in rows)) if rows else len(h)
              for i, h in enumerate(headers)]
    numeric = [bool(rows) and all(_NUMERIC_CELL.match(r[i]) for r in rows)
               for i in range(len(headers))]

    def line(cells: Sequence[str]) -> str:
        """One padded table line."""
        return "  ".join(
            c.rjust(w) if num else c.ljust(w)
            for c, w, num in zip(cells, widths, numeric, strict=True)
        ).rstrip()

    return "\n".join([line(headers), *(line(row) for row in rows)])


def _print_json(data: Any) -> None:
    """Print ``data`` to stdout as indented JSON, Hangul left unescaped.

    Args:
        data: Any JSON-serialisable value.
    """
    print(json.dumps(data, ensure_ascii=False, indent=2))


#: ``--format`` choices. ``table`` is each command's human-readable output.
FORMATS = ("table", "json", "jsonl", "csv")

# Response keys that say how the call went, not what it returned (left out of tables).
_STATUS_KEYS = frozenset({"return_code", "return_msg", "cont-yn", "next-key"})


def _cell(value: Any) -> str:
    """One CSV/table cell: strings as they are, nested values as JSON, None empty."""
    if value is None:
        return ""
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False)
    return str(value)


def _records(data: Any) -> list[dict[str, Any]]:
    """The record list of a response (or of a ``request_all`` list), else empty."""
    _, records = extract_records(data)
    return records


def _scalars(data: Any) -> dict[str, Any]:
    """The non-list, non-object fields of a response dict (empty for a list)."""
    if not isinstance(data, Mapping):
        return {}
    return {k: v for k, v in data.items() if not isinstance(v, (list, dict))}


def _columns(rows: Sequence[Mapping[str, Any]]) -> list[str]:
    """Every key of ``rows``, in first-seen order."""
    seen: dict[str, None] = {}
    for row in rows:
        seen.update(dict.fromkeys(row))
    return list(seen)


def _records_table(records: list[dict[str, Any]]) -> str:
    """Records as a text table: pandas (numbers converted) if installed, else raw strings."""
    try:
        from kiwoom_client.parsing import to_dataframe

        frame = to_dataframe(records)
    except ImportError:
        columns = _columns(records)
        return _table(columns, [[_cell(r.get(c)) for c in columns] for r in records])
    return str(frame.to_string(index=False))


def _emit(data: Any, fmt: str) -> None:
    """Print a response (dict) or row list in ``fmt`` (``json``/``jsonl``/``csv``/``table``).

    ``json`` prints ``data`` unchanged. ``jsonl`` and ``csv`` print one line per
    record (the response's record list, see :func:`extract_records`), or the
    response's plain fields as one row when it has no record list. ``table``
    prints the plain fields as ``key value`` lines, then the records.

    Args:
        data: A response dict or a list of rows.
        fmt: One of :data:`FORMATS`.
    """
    if fmt == "json":
        _print_json(data)
        return
    records = _records(data)
    rows = records or ([_scalars(data)] if _scalars(data) else [])
    if fmt == "jsonl":
        for row in rows:
            print(json.dumps(row, ensure_ascii=False))
        return
    if fmt == "csv":
        columns = _columns(rows)
        writer = csv.writer(sys.stdout, lineterminator="\n")
        if columns:
            writer.writerow(columns)
        writer.writerows([_cell(row.get(c)) for c in columns] for row in rows)
        return
    scalars = {k: v for k, v in _scalars(data).items() if k not in _STATUS_KEYS}
    if scalars:
        print(_table(["field", "value"], [[k, _cell(v)] for k, v in scalars.items()]))
    if records:
        if scalars:
            print()
        print(_records_table(records))
    if not scalars and not records:
        print("(표시할 값이 없습니다)")
    if isinstance(data, Mapping) and data.get("cont-yn") == "Y":
        print("kiwoom: 다음 페이지가 있습니다 — 전부 받으려면 --all", file=sys.stderr)


#: First line of every ``--demo`` run, so synthetic prices are never mistaken for quotes.
DEMO_BANNER = "[데모] 가상 데이터 — 실제 시세·계좌가 아닙니다 (키움 서버에 연결하지 않음)"


def _open_api(args: argparse.Namespace, validate_params: bool | str = False) -> Any:
    """Build the client the global options ask for.

    ``--demo`` gives :meth:`KiwoomAPI.demo` (and warns on stderr if a key is
    configured); otherwise the key comes from :meth:`KiwoomAPI.from_env`,
    with ``--mock``/``--live`` overriding ``KIWOOM_IS_MOCK``.

    Args:
        args: Parsed command-line arguments.
        validate_params: Passed to the client (``"error"`` for ``call``).

    Returns:
        A :class:`~kiwoom_client.KiwoomAPI`; the caller closes it.

    Raises:
        ValueError: If the key or secret is missing or ``KIWOOM_IS_MOCK`` is
            not a boolean.
        FileNotFoundError: If ``--env-file`` does not exist.
    """
    from kiwoom_client import KiwoomAPI

    if getattr(args, "profile", None) is not None:
        return _open_profile(args, validate_params)
    if getattr(args, "demo", False):
        if os.environ.get("KIWOOM_APP_KEY") or getattr(args, "env_file", None):
            print("kiwoom: --demo 라서 설정된 앱키는 쓰지 않습니다 (데모가 우선).", file=sys.stderr)
        return KiwoomAPI.demo(validate_params=validate_params)
    is_mock: bool | None = None
    if getattr(args, "mock", False):
        is_mock = True
    elif getattr(args, "live", False):
        is_mock = False
    return KiwoomAPI.from_env(getattr(args, "env_file", None), is_mock=is_mock,
                              validate_params=validate_params)


def _open_profile(args: argparse.Namespace, validate_params: bool | str) -> Any:
    """Build the client of ``--profile``; the profile decides mock/live.

    Args:
        args: Parsed arguments (``args.profile`` is set).
        validate_params: Passed to the client.

    Returns:
        A :class:`~kiwoom_client.KiwoomAPI`.

    Raises:
        ValueError: ``--demo``/``--env-file`` given too, or ``--mock``/``--live``/
            ``KIWOOM_IS_MOCK`` that contradict the profile
            (:class:`~kiwoom_client.errors.KiwoomProfileError` is a ValueError).
    """
    from kiwoom_client import KiwoomAPI
    from kiwoom_client._env import parse_bool
    from kiwoom_client.profiles import get_profile

    if getattr(args, "demo", False):
        raise ValueError("--profile 과 --demo 는 함께 쓸 수 없습니다")
    if getattr(args, "env_file", None):
        raise ValueError("--profile 과 --env-file 은 함께 쓸 수 없습니다 (키 위치는 프로필에 있음)")
    is_mock: bool | None = None
    if getattr(args, "mock", False):
        is_mock = True
    elif getattr(args, "live", False):
        is_mock = False
    raw = os.environ.get("KIWOOM_IS_MOCK", "")
    declared = parse_bool(raw) if raw.strip() else None
    if is_mock is not None and declared is not None and is_mock != declared:
        declared = None  # an explicit --mock/--live overrides the variable, as without a profile
    api = KiwoomAPI.from_profile(
        args.profile, is_mock=is_mock if is_mock is not None else declared,
        validate_params=validate_params,
    )  # fmt: skip
    print(f"kiwoom: 프로필 {args.profile} ({get_profile(args.profile).server_label})",
          file=sys.stderr)  # fmt: skip
    return api


def _cmd_profiles(args: argparse.Namespace) -> None:
    """``kiwoom profiles list|add|remove`` — the profiles file, never a key.

    Args:
        args: Parsed arguments.
    """
    from kiwoom_client.profiles import (
        Profile,
        default_profiles_path,
        load_profiles,
        remove_profile,
        save_profile,
    )

    path = default_profiles_path()
    action = args.profiles_action
    if action == "add":
        env_file = args.add_env_file
        if env_file is not None:
            env_file = os.path.abspath(os.path.expanduser(env_file))
        profile = Profile(
            name=args.name, is_mock=args.add_mock, env_file=env_file, keychain=args.add_keychain
        )
        save_profile(profile, path)
        print(f"프로필 {profile.name} 추가: {profile.server_label} · {profile.source} ({path})")
        return
    if action == "remove":
        remove_profile(args.name, path)
        print(f"프로필 {args.name} 삭제 ({path}) — .env 파일·키체인 항목은 그대로 둡니다")
        return
    profiles = load_profiles(path)
    if args.format == "json":
        _print_json({
            "file": str(path),
            "profiles": [
                {"name": p.name, "server": p.server, "source": p.source} for p in profiles.values()
            ],
        })  # fmt: skip
        return
    if not profiles:
        print(f"프로필이 없습니다 ({path}). 추가: kiwoom profiles add NAME "
              "--env-file PATH --mock")  # fmt: skip
        return
    print(_table(["name", "server", "keys from"],
                 [[p.name, p.server_label, p.source] for p in profiles.values()]))  # fmt: skip
    print(f"({path})")


def _resolve_code(api: Any, text: str) -> str:
    """A stock code as typed, or the code of the stock with that exact name.

    Args:
        api: The client, used for the name lookup (ka10099).
        text: A 6-character code (optionally ``_NX``/``_AL``) or an exact name.
            KOSPI and KOSDAQ are searched first, then ETFs too.

    Returns:
        The upper-cased code without an A/J/Q prefix, or the code found for
        the name.

    Raises:
        LookupError: If no stock or several stocks have that exact name.
    """
    candidate = text.strip().upper()
    match = _CODE.match(candidate)
    if match:
        return match.group(1)
    try:
        return str(api.stock_code(text))
    except LookupError:  # the listings already read are cached
        return str(api.stock_code(text, markets=NAME_MARKETS))


# --- subcommands -------------------------------------------------------------


def _cmd_quote(api: Any, args: argparse.Namespace) -> None:
    """``kiwoom quote``: print price, change, OHLC and volume (ka10001).

    Args:
        api: The client.
        args: Parsed arguments (``stock``, ``format``).
    """
    code = _resolve_code(api, args.stock)
    data = api.stock_info.basic_stock_info(stk_cd=code)
    if args.format != "table":
        _emit(data, args.format)
        return
    price = _unsigned_number(data.get("cur_prc"))
    print(f"{data.get('stk_nm', '?')} ({data.get('stk_cd', code)})")
    print(f"  현재가  {_fmt(price)}  ({_fmt(_signed(data.get('flu_rt')), signed=True)}%)")
    print(
        "  시/고/저  "
        + " / ".join(_fmt(_unsigned_number(data.get(k))) for k in ("open_pric", "high_pric",
                                                                    "low_pric"))
    )
    print(f"  거래량  {_fmt(_signed(data.get('trde_qty')))}")


def _today() -> str:
    """Today in Korea as ``YYYYMMDD``, whatever the computer's time zone."""
    return datetime.now(timezone(timedelta(hours=9))).strftime("%Y%m%d")


def _cmd_chart(api: Any, args: argparse.Namespace) -> None:
    """``kiwoom chart``: print the last ``-n`` bars, oldest first.

    Daily/weekly/monthly/yearly bars use ``--date`` (default today) as the
    base date; minute/tick bars use ``--scope`` and, for minutes, an optional
    ``--date``.

    Args:
        api: The client.
        args: Parsed arguments (``stock``, ``kind``, ``scope``, ``date``,
            ``n``, ``raw_price``, ``format``).
    """
    code = _resolve_code(api, args.stock)
    kind = args.kind or "daily"
    params: dict[str, Any] = {"stk_cd": code, "upd_stkpc_tp": "0" if args.raw_price else "1"}
    if kind in ("minute", "tick"):
        params["tic_scope"] = str(args.scope)
        if kind == "minute" and args.date:
            params["base_dt"] = args.date
    else:
        params["base_dt"] = args.date or _today()
    data = getattr(api.chart, _CHART_KINDS[kind])(**params)
    if args.format != "table":
        _emit(data, args.format)
        return
    _, records = extract_records(data)
    records = list(reversed(records[: args.n]))  # Kiwoom sends newest first
    time_key = "cntr_tm" if kind in ("minute", "tick") else "dt"
    rows = [
        [str(r.get(time_key, ""))]
        + [_fmt(_unsigned_number(r.get(k)))
           for k in ("open_pric", "high_pric", "low_pric", "cur_prc", "trde_qty")]
        for r in records
    ]
    print(f"{code} {kind}")
    print(_table(["time" if time_key == "cntr_tm" else "date",
                  "open", "high", "low", "close", "volume"], rows))


def _cmd_balance(api: Any, args: argparse.Namespace) -> None:
    """``kiwoom balance``: print account totals and holdings (kt00018).

    Args:
        api: The client.
        args: Parsed arguments (``exchange``, ``format``).
    """
    data = api.account.evaluation_balance_detail(qry_tp="1", dmst_stex_tp=args.exchange)
    if args.format != "table":
        _emit(data, args.format)
        return
    totals = [
        ("총매입", "tot_pur_amt"), ("총평가", "tot_evlt_amt"), ("평가손익", "tot_evlt_pl"),
        ("추정예탁자산", "prsm_dpst_aset_amt"),
    ]
    for label, key in totals:
        print(f"  {label}  {_fmt(_signed(data.get(key)), signed=key == 'tot_evlt_pl')}")
    print(f"  수익률  {_fmt(_signed(data.get('tot_prft_rt')), signed=True)}%")
    holdings = [h for h in data.get("acnt_evlt_remn_indv_tot") or [] if isinstance(h, dict)]
    if not holdings:
        print("  (보유 종목 없음)")
        return
    rows = [
        [
            str(h.get("stk_cd", "")).lstrip("AJQ"),
            str(h.get("stk_nm", "")),
            _fmt(_signed(h.get("rmnd_qty"))),
            _fmt(_signed(h.get("pur_pric"))),
            _fmt(_signed(h.get("cur_prc"))),
            _fmt(_signed(h.get("evltv_prft")), signed=True),
            _fmt(_signed(h.get("prft_rt")), signed=True),
        ]
        for h in holdings
    ]
    print(_table(["code", "name", "qty", "avg", "price", "P/L", "%"], rows))


def _cmd_find(api: Any, args: argparse.Namespace) -> None:
    """``kiwoom find``: print stocks whose name or code matches (ka10099).

    Args:
        api: The client.
        args: Parsed arguments (``query``, ``n``, ``format``).
    """
    hits = api.find_stock(args.query, limit=args.n)
    if args.format != "table":
        _emit(hits, args.format)
        return
    if not hits:
        print(f"'{args.query}' 와 맞는 종목이 없습니다.")
        return
    print(_table(["code", "name", "market"],
                 [[str(h.get("code", "")), str(h.get("name", "")),
                   str(h.get("marketName", ""))] for h in hits]))


def _cmd_endpoints(args: argparse.Namespace) -> None:
    """``kiwoom endpoints``: list method ↔ api_id pairs from the catalog, offline.

    Args:
        args: Parsed arguments (``query`` matched case-insensitively against
            api_id, method and TR name; ``format``).
    """
    from kiwoom_client import spec

    query = (args.query or "").strip().lower()
    rows = []
    for (module, method), api_id in sorted(spec.endpoint_index().items()):
        try:
            name = spec.get(api_id).name
        except KeyError:
            name = ""
        haystack = f"{api_id} {module}.{method} {name}".lower()
        if query and query not in haystack:
            continue
        rows.append({"api_id": api_id, "method": f"api.{module}.{method}", "name": name})
    if args.format != "table":
        _emit(rows, args.format)
        return
    if not rows:
        print(f"'{args.query}' 와 맞는 엔드포인트가 없습니다.")
        return
    print(_table(["api_id", "method", "name"],
                 [[r["api_id"], r["method"], r["name"]] for r in rows]))


# --- call: any read-only REST TR ----------------------------------------------

#: Endpoint modules ``kiwoom call`` may use: every method in them only reads.
#: An allowlist, not a denylist — a module missing here (``order``,
#: ``credit_order``, ``us.order``, ``us.currency_exchange``, or one added
#: later) is refused until it is added on purpose. ``tests/test_cli.py``
#: checks every catalog TR outside it is refused and that none inside it
#: looks like an order, request, issue or revocation.
READ_ONLY_MODULES: frozenset[str] = frozenset({
    "account", "stock_info", "market", "chart", "ranking", "sector",
    "foreign_institution", "short_selling", "slb", "theme", "elw", "etf",
    "us.account", "us.stock_info", "us.market", "us.chart", "us.ranking", "us.sector",
    "us.investment_info", "us.watchlist",
})

#: Read-only ``(module, method)`` pairs inside modules that also change state:
#: orderable quantity (ust31490 — sent to the order URL but only answers a
#: number), estimated exchange amount (ust31300) and the exchange rate
#: (ust31301). The buy/sell/modify/cancel orders and the exchange request
#: (ust31302) next to them stay refused.
READ_ONLY_METHODS: frozenset[tuple[str, str]] = frozenset({
    ("us.order", "orderable_quantity"),
    ("us.currency_exchange", "estimated_exchange_amount"),
    ("us.currency_exchange", "exchange_rate"),
})

# Second line of defence: a TR posted to an order URL is refused even inside an
# allowlisted module, unless READ_ONLY_METHODS names it.
_ORDER_URL = re.compile(r"/(?:crd)?ordr/?$")


class CallRefused(KiwoomError, ValueError):
    """``kiwoom call`` was asked for a TR that is not on the read-only allowlist.

    Raised before any client, token or request exists.
    """


def _read_only(module: str, method: str, api_id: str) -> bool:
    """Whether ``api.<module>.<method>`` (TR ``api_id``) is on the read-only allowlist.

    Args:
        module: Module path (``"chart"``, ``"us.order"``).
        method: Method name.
        api_id: The TR the method sends.

    Returns:
        True for a :data:`READ_ONLY_METHODS` pair, or a method of a
        :data:`READ_ONLY_MODULES` module whose TR is in the catalog and is not
        sent to an order URL; False otherwise (fail closed).
    """
    from kiwoom_client import spec

    if (module, method) in READ_ONLY_METHODS:
        return True
    if module not in READ_ONLY_MODULES:
        return False
    try:
        url = spec.get(api_id).url
    except KeyError:
        return False
    return not _ORDER_URL.search(url)


def call_target(target: str) -> tuple[str, str, str]:
    """Resolve ``kiwoom call``'s target and check it against the allowlist. Offline.

    Args:
        target: An api_id (``ka10081``) or ``module.method``
            (``chart.stock_daily_chart``, ``us.chart.daily_chart``; a leading
            ``api.`` and trailing ``()`` are ignored).

    Returns:
        ``(module, method, api_id)`` of a read-only REST method.

    Raises:
        LookupError: Neither a catalog api_id nor a REST method.
        CallRefused: A TR that changes state or is not a wrapped REST method
            (orders, exchange request, token issue/revoke, WebSocket, …).
    """
    from kiwoom_client import spec

    text = target.strip().removeprefix("api.").removesuffix("()")
    if "." in text:
        module, _, method = text.rpartition(".")
        found = spec.endpoint_index().get((module, method))
        if found is None:
            raise LookupError(f"REST 엔드포인트 메서드가 아닙니다: {target!r} "
                              "(kiwoom endpoints <검색어> 로 찾기)")
        api_id = found
    else:
        api_id = text
        try:
            tr = spec.get(api_id)
        except KeyError:
            raise LookupError(f"카탈로그에 없는 api_id: {target!r} "
                              "(kiwoom endpoints <검색어> 로 찾기)") from None
        where = spec.method_for(api_id)
        if where is None:
            raise CallRefused(
                f"{api_id} ({tr.name}) 는 kiwoom call 로 부를 수 없습니다 — "
                "감싼 REST 조회 메서드가 아닙니다 (토큰 발급·폐기, WebSocket 등)"
            )
        module, method = where
    if not _read_only(module, method, api_id):
        name = spec.get(api_id).name if api_id in spec.api_ids() else "?"
        raise CallRefused(
            f"{api_id} ({name}, api.{module}.{method}) 는 거부합니다 — kiwoom call 은 읽기 전용 "
            "TR 만 부릅니다. 주문·환전 신청·토큰 폐기처럼 상태를 바꾸는 TR 은 검토할 수 있는 "
            "코드에서 부르세요. 아무것도 전송하지 않았습니다"
        )
    return module, method, api_id


def _call_body(api_id: str, items: Sequence[str]) -> dict[str, Any]:
    """``key=value`` arguments → request body, checked against the catalog. Offline.

    Args:
        api_id: The TR.
        items: ``key=value`` strings; ``from_=`` is sent as ``from``.

    Returns:
        The body, values as strings.

    Raises:
        ValueError: An item without ``=``, an empty key or a repeated key.
        KiwoomParamError: Unknown or missing required fields
            (``validate_params="error"``, before any request).
    """
    from kiwoom_client._keyword_fields import request_fields
    from kiwoom_client.spec.validation import KiwoomParamError, check_params

    body: dict[str, Any] = {}
    for item in items:
        key, sep, value = item.partition("=")
        key = key.strip()
        if not sep or not key:
            raise ValueError(f"필드는 key=value 로 씁니다: {item!r}")
        if key in body:
            raise ValueError(f"필드 {key!r} 를 두 번 넘겼습니다")
        body[key] = value
    try:
        body = request_fields(api_id, body)
    except TypeError as exc:
        raise ValueError(str(exc)) from None
    problems = check_params(api_id, body)
    if problems:
        raise KiwoomParamError(api_id, problems)
    return body


def _list_key(api_id: str) -> str | None:
    """The response's record-list field when the catalog has exactly one, else None."""
    from kiwoom_client import spec

    lists = [f.id for f in spec.get(api_id).response if f.type == "list" and f.parent is None]
    return lists[0] if len(lists) == 1 else None


def _call_help(target: str) -> str:
    """``kiwoom call <target> --help``: a command-line example and :func:`spec.describe`."""
    from kiwoom_client import spec

    module, method, api_id = call_target(target)
    tr = spec.get(api_id)
    example = " ".join(f"{f}=..." for f in tr.required_fields)
    return (f"kiwoom call {api_id} {example}".rstrip()
            + f"   # = kiwoom call {module}.{method} ...\n\n" + spec.describe(api_id))


def _cmd_call(api: Any, args: argparse.Namespace) -> None:
    """``kiwoom call``: one read-only TR, or every page with ``--all``.

    The target and body were checked by :func:`call_target` and
    :func:`_call_body` before the client was built.

    Args:
        api: The client (built with ``validate_params="error"``).
        args: Parsed arguments (``call`` = ``(module, method, api_id)``,
            ``body``, ``all``, ``max_pages``, ``format``).
    """
    from kiwoom_client._registry import module_at

    module, method, api_id = args.call
    endpoint = module_at(api, module)
    if args.all or args.max_pages is not None:
        extra = {} if args.max_pages is None else {"max_pages": args.max_pages}
        data: Any = api.request_all(endpoint.RESOURCE_URL, api_id, args.body,
                                    data_key=_list_key(api_id), **extra)
    else:
        data = getattr(endpoint, method)(**args.body)
    _emit(data, args.format)


def _positive(text: str) -> int:
    """argparse type: an integer >= 1."""
    value = int(text)
    if value < 1:
        raise argparse.ArgumentTypeError("1 이상이어야 합니다")
    return value


# --- parser ------------------------------------------------------------------


def _common(suppress: bool) -> argparse.ArgumentParser:
    """Global options, accepted before or after the subcommand.

    Args:
        suppress: True for the copy attached to each subcommand: its defaults
            are ``argparse.SUPPRESS`` so it does not overwrite a value given
            before the subcommand.

    Returns:
        A parent parser (``add_help=False``).
    """
    default: Any = argparse.SUPPRESS if suppress else None
    flag_default: Any = argparse.SUPPRESS if suppress else False
    common = argparse.ArgumentParser(add_help=False)
    server = common.add_mutually_exclusive_group()
    server.add_argument("--mock", action="store_true", default=flag_default,
                        help="모의투자 서버 (KIWOOM_IS_MOCK 무시)")
    server.add_argument("--live", action="store_true", default=flag_default,
                        help="실전투자 서버 (KIWOOM_IS_MOCK 무시)")
    server.add_argument("--demo", action="store_true", default=flag_default,
                        help="키 없이 가상 데이터로 체험 (어디에도 연결하지 않음, 시세는 가짜)")
    complete_files(common.add_argument("--env-file", metavar="PATH", default=default,
                                       help=".env 파일 경로 (환경변수가 우선)"))
    common.add_argument("--profile", metavar="NAME", default=default,
                        help="이름 붙인 인증 프로필의 키·서버로 (kiwoom profiles list). "
                             "--mock/--live 는 프로필과 같아야 함")
    common.add_argument("--json", action="store_true", default=flag_default,
                        help="가공하지 않은 응답 JSON 출력 (= --format json)")
    common.add_argument("--format", choices=FORMATS, default=default,
                        help="출력 형식 (기본 table; jsonl·csv 는 레코드 한 줄씩)")
    common.add_argument("-v", "--verbose", action="store_true", default=flag_default,
                        help="DEBUG 로그 (요청 추적)")
    return common


def build_parser() -> argparse.ArgumentParser:
    """The ``kiwoom`` argument parser with all subcommands.

    Returns:
        A parser whose ``command`` destination names the subcommand.
    """
    parser = argparse.ArgumentParser(
        prog="kiwoom",
        description="키움 REST API 조회용 CLI (주문 기능 없음). "
                    "키: KIWOOM_APP_KEY / KIWOOM_APP_SECRET / KIWOOM_IS_MOCK. "
                    "키 없이 체험: kiwoom --demo quote 삼성전자",
        parents=[_common(suppress=False)],
    )
    sub = parser.add_subparsers(dest="command", required=True, metavar="COMMAND")
    common = [_common(suppress=True)]

    p = sub.add_parser("quote", parents=common, help="현재가 (ka10001)")
    p.add_argument("stock", help="종목코드(005930) 또는 정확한 종목명")

    p = sub.add_parser("chart", parents=common, help="차트 (일·주·월·년·분·틱)")
    p.add_argument("stock", help="종목코드 또는 정확한 종목명")
    kinds = p.add_mutually_exclusive_group()
    for kind in ("daily", "weekly", "monthly", "yearly"):
        kinds.add_argument(f"--{kind}", dest="kind", action="store_const", const=kind)
    kinds.add_argument("--minute", dest="kind", action="store_const", const="minute",
                       help="분봉 (--scope 분, 기본 1)")
    kinds.add_argument("--tick", dest="kind", action="store_const", const="tick",
                       help="틱봉 (--scope 틱, 기본 1)")
    p.add_argument("--scope", type=int, default=1, help="분·틱 범위 (1,3,5,10,...)")
    p.add_argument("--date", metavar="YYYYMMDD", help="기준일 (기본: 오늘)")
    p.add_argument("-n", type=int, default=20, help="표시할 봉 수 (기본 20)")
    p.add_argument("--raw-price", action="store_true", help="수정주가 미적용")

    p = sub.add_parser("balance", parents=common, help="계좌평가잔고 (kt00018)")
    p.add_argument("--exchange", choices=["KRX", "NXT"], default="KRX")

    p = sub.add_parser("find", parents=common, help="종목 검색 (ka10099)")
    p.add_argument("query", help="종목명 일부 또는 코드")
    p.add_argument("-n", type=int, default=10, help="최대 결과 수")

    p = sub.add_parser("endpoints", parents=common, help="메서드 ↔ TR 목록 검색 (키 불필요)")
    complete_words(p.add_argument("query", nargs="?", help="api_id·메서드·TR 이름 일부"),
                   _endpoint_words)

    p = sub.add_parser(
        "call", parents=common, add_help=False,
        help="읽기 전용 TR 아무거나 (주문·환전 신청·토큰 폐기는 거부)",
        description="api_id 나 모듈.메서드 로 조회 TR 하나를 부릅니다. 필드는 key=value. "
                    "주문·신용주문·미국주식 주문·환전 신청·토큰 발급/폐기는 거부합니다. "
                    "필드 도움말: kiwoom call <api_id> --help",
    )
    p.add_argument("-h", "--help", dest="call_help", action="store_true",
                   help="도움말 (대상을 주면 그 TR 의 필드)")
    complete_words(p.add_argument("target", nargs="?", metavar="API_ID|MODULE.METHOD",
                                  help="ka10081 또는 chart.stock_daily_chart"),
                   _call_words)
    p.add_argument("fields", nargs="*", metavar="KEY=VALUE", help="요청 필드 (stk_cd=005930)")
    p.add_argument("--all", action="store_true", help="연속조회로 모든 페이지 (request_all)")
    p.add_argument("--max-pages", type=_positive, metavar="N",
                   help="--all 의 최대 페이지 수 (주면 --all 로 봄)")

    p = sub.add_parser("profiles", help="인증 프로필 목록·추가·삭제 (키는 출력·저장하지 않음)",
                       description="이름 → (키 위치, 모의/실전) 파일을 관리합니다. 키 자체는 "
                                   ".env 파일이나 kiwoomcli 키체인에 두고, 이 파일엔 넣지 "
                                   "않습니다. 파일: ~/.kiwoom-client/profiles.json "
                                   "(KIWOOM_PROFILES_FILE).")
    actions = p.add_subparsers(dest="profiles_action", metavar="ACTION")
    actions.add_parser("list", help="프로필 목록 (기본)")
    add = actions.add_parser("add", help="프로필 추가 — 서버(--mock/--live)를 꼭 적는다")
    add.add_argument("name", help="프로필 이름")
    source = add.add_mutually_exclusive_group(required=True)
    complete_files(source.add_argument("--env-file", dest="add_env_file", metavar="PATH",
                                       help="KIWOOM_APP_KEY/SECRET 이 든 .env 파일"))
    source.add_argument("--keychain", dest="add_keychain", metavar="ALIAS",
                        help="kiwoomcli setup 의 계좌 별칭 (keychain extra 필요)")
    server = add.add_mutually_exclusive_group(required=True)
    server.add_argument("--mock", dest="add_mock", action="store_true", default=None,
                        help="모의투자 프로필")
    server.add_argument("--live", dest="add_mock", action="store_false",
                        help="실전투자 프로필")
    rm = actions.add_parser("remove", help="프로필 삭제 (.env·키체인은 그대로)")
    rm.add_argument("name", help="프로필 이름")

    add_completion_command(sub, "kiwoom")
    return parser


def _endpoint_words() -> list[str]:
    """``endpoints`` query completions: every api_id and ``module.method``, offline.

    Returns:
        Sorted api_ids, then sorted ``module.method`` names, from the bundled catalog.
    """
    from kiwoom_client import spec

    index = spec.endpoint_index()
    return sorted(set(index.values())) + sorted(f"{m}.{n}" for m, n in index)


def _call_words() -> list[str]:
    """``call`` target completions: allowlisted api_ids, then ``module.method`` names.

    Returns:
        Only targets :func:`call_target` accepts, so refused TRs are never offered.
    """
    from kiwoom_client import spec

    allowed = [(m, n, a) for (m, n), a in spec.endpoint_index().items() if _read_only(m, n, a)]
    return sorted({a for _, _, a in allowed}) + sorted(f"{m}.{n}" for m, n, _ in allowed)


def _resolve_format(args: argparse.Namespace) -> None:
    """Set ``args.format`` from ``--format`` / ``--json`` (an alias of ``--format json``).

    Raises:
        ValueError: ``--json`` together with another ``--format``.
    """
    fmt = getattr(args, "format", None)
    if args.json:
        if fmt not in (None, "json"):
            raise ValueError(f"--json 과 --format {fmt} 는 함께 쓸 수 없습니다")
        fmt = "json"
    args.format = fmt or "table"


def _prepare_call(args: argparse.Namespace) -> str | None:
    """Check a ``call`` before any client exists: allowlist, then fields.

    Sets ``args.call`` and ``args.body``.

    Returns:
        Help text to print instead of calling (``--help``), else None.

    Raises:
        CallRefused: A state-changing or unwrapped TR.
        LookupError: An unknown target.
        ValueError: Bad ``key=value`` items or no target.
        KiwoomParamError: Fields that do not match the catalog.
    """
    if args.call_help:
        if args.target is None:
            return str(_call_parser().format_help())
        return _call_help(args.target)
    if args.target is None:
        raise ValueError("call 대상(api_id 또는 모듈.메서드)이 필요합니다 — kiwoom call --help")
    args.call = call_target(args.target)
    args.body = _call_body(args.call[2], args.fields)
    return None


def _call_parser() -> argparse.ArgumentParser:
    """The ``call`` subparser (for its help text)."""
    sub = next(a for a in build_parser()._actions if isinstance(a, argparse._SubParsersAction))
    parser: argparse.ArgumentParser = sub.choices["call"]
    return parser


_COMMANDS: dict[str, Callable[[Any, argparse.Namespace], None]] = {
    "quote": _cmd_quote,
    "chart": _cmd_chart,
    "balance": _cmd_balance,
    "find": _cmd_find,
    "call": _cmd_call,
}


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point of the ``kiwoom`` script. Returns the exit status.

    Library, lookup, value, OS and HTTP errors are printed to stderr as one
    line instead of a traceback.

    Args:
        argv: Arguments without the program name; None reads ``sys.argv``.

    Returns:
        0 on success, 1 on a handled error. argparse exits with 2 on bad
        usage.
    """
    tolerate_legacy_encoding()
    args = build_parser().parse_args(argv)
    if args.verbose:
        logging.basicConfig(level=logging.DEBUG, format="%(levelname)s %(name)s %(message)s")
    try:
        _resolve_format(args)
        if args.command == "endpoints":
            _cmd_endpoints(args)
            return 0
        if args.command == "profiles":
            _cmd_profiles(args)
            return 0
        if args.command == "completion":
            sys.stdout.write(render_completion(build_parser(), args.shell))
            return 0
        validate: bool | str = False
        if args.command == "call":
            # Allowlist and fields are checked here, before any client or token exists.
            help_text = _prepare_call(args)
            if help_text is not None:
                print(help_text.rstrip("\n"))
                return 0
            validate = "error"
        if args.demo:
            # Machine formats keep stdout parseable (each response carries "_demo").
            print(DEMO_BANNER, file=sys.stdout if args.format == "table" else sys.stderr)
        with _open_api(args, validate_params=validate) as api:
            _COMMANDS[args.command](api, args)
        return 0
    except (KiwoomError, LookupError, ValueError, OSError, httpx.HTTPError) as exc:
        print(f"kiwoom: {exc}", file=sys.stderr)
        if args.command == "call" and getattr(exc, "problems", None) and args.target:
            print(f"필드 도움말: kiwoom call {args.target} --help", file=sys.stderr)
        return 1


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
