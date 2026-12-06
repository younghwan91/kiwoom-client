"""Edge cases for stock lookup (kiwoom_client.stocks) beyond test_stocks.py:
ambiguous codes, name-vs-code precedence, odd records, cache boundaries, and
a failed listing request through the facade (HTTP mocked, mock server only).
"""

from __future__ import annotations

import httpx
import pytest

from kiwoom_client import KiwoomAPI
from kiwoom_client.errors import KiwoomRequestError
from kiwoom_client.stocks import StockCache, pick_stock_code, search_stocks

URL = "https://mockapi.kiwoom.com/api/dostk/stkinfo"
TOKEN_URL = "https://mockapi.kiwoom.com/oauth2/token"


class TestSearchStocksEdges:
    def test_empty_records(self):
        assert search_stocks([], "삼성") == []

    def test_limit_zero(self):
        assert search_stocks([{"code": "005930", "name": "삼성전자"}], "삼성", limit=0) == []

    def test_non_str_code_and_missing_fields(self):
        records = [{"code": 5930, "name": "X"}, {"code": "123456"}, {"name": "이름만"}, {}]
        assert search_stocks(records, "5930")[0]["name"] == "X"
        assert search_stocks(records, "123456") == [{"code": "123456"}]
        assert search_stocks(records, "이름만") == [{"name": "이름만"}]

    def test_code_with_whitespace_is_stripped(self):
        hits = search_stocks([{"code": " 005930 ", "name": "삼성전자"}], "005930")
        assert len(hits) == 1

    def test_same_rank_same_length_ties_go_to_code(self):
        records = [{"code": "200000", "name": "가나"}, {"code": "100000", "name": "가다"}]
        assert [h["code"] for h in search_stocks(records, "가")] == ["100000", "200000"]

    def test_exact_code_outranks_exact_name(self):
        records = [{"code": "999999", "name": "ABC123"}, {"code": "ABC123", "name": "알파"}]
        assert [h["code"] for h in search_stocks(records, "abc123")] == ["ABC123", "999999"]


class TestPickStockCodeEdges:
    def test_exact_name_beats_exact_code(self):
        # search ranks the code match first, but pick prefers an exact *name*.
        records = [{"code": "ABC123", "name": "알파"}, {"code": "999999", "name": "ABC123"}]
        assert pick_stock_code(records, "ABC123") == "999999"

    def test_same_code_in_two_records_is_ambiguous(self):
        records = [
            {"code": "005930", "name": "삼성전자", "marketName": "거래소"},
            {"code": "005930", "name": "삼성전자(NXT)", "marketName": "NXT"},
        ]
        with pytest.raises(LookupError, match="여러 종목") as info:
            pick_stock_code(records, "005930")
        assert "거래소" in str(info.value) and "NXT" in str(info.value)

    def test_not_found_without_near_matches_has_no_candidate_list(self):
        with pytest.raises(LookupError) as info:
            pick_stock_code([{"code": "005930", "name": "삼성전자"}], "카카오")
        assert "정확히 같은 종목이 없습니다" in str(info.value)
        assert "비슷한 종목" not in str(info.value)

    def test_candidate_list_is_capped_at_five(self):
        records = [{"code": f"00000{i}", "name": f"테스트{i}"} for i in range(7)]
        with pytest.raises(LookupError, match="비슷한 종목") as info:
            pick_stock_code(records, "테스트")
        assert str(info.value).count("(00000") == 5

    @pytest.mark.parametrize("name", ["", "   "])
    def test_blank_name(self, name):
        with pytest.raises(LookupError):
            pick_stock_code([{"code": "005930", "name": "삼성전자"}], name)

    def test_empty_records(self):
        with pytest.raises(LookupError):
            pick_stock_code([], "삼성전자")

    def test_returns_str_for_int_code(self):
        assert pick_stock_code([{"code": 5930, "name": "X"}], "X") == "5930"


class TestStockCacheEdges:
    def test_store_skips_non_mappings_and_copies(self):
        cache = StockCache()
        original = {"code": "1", "name": "a"}
        cache.store("0", [original, "junk", None, 3])
        original["name"] = "changed"
        assert cache.records(["0"]) == [{"code": "1", "name": "a"}]

    def test_unknown_market_has_no_records(self):
        assert StockCache().records(["99"]) == []

    def test_zero_ttl_is_always_stale(self):
        # now - fetched >= 0 always holds on a monotonic clock.
        cache = StockCache()
        cache.store("0", [])
        assert cache.stale(["0"], cache_ttl=0) == ["0"]
        assert cache.stale(["0"]) == []

    def test_stored_empty_listing_counts_as_fetched(self):
        cache = StockCache()
        cache.store("10", [])
        assert cache.stale(["10"]) == []
        assert cache.records(["10"]) == []


class TestFacadeListingFailure:
    def test_http_error_is_raised_and_nothing_is_cached(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json={"token": "t", "expires_in": 3600})
        httpx_mock.add_response(url=URL, status_code=500, json={"return_msg": "down"})
        kospi = [{"code": "005930", "name": "삼성전자"}]
        kosdaq = [{"code": "247540", "name": "에코프로비엠"}]
        httpx_mock.add_response(url=URL, json={"return_code": 0, "list": kospi})
        httpx_mock.add_response(url=URL, json={"return_code": 0, "list": kosdaq})

        with KiwoomAPI("k", "s", is_mock=True, rate_limit=None) as api:
            with pytest.raises(httpx.HTTPStatusError):
                api.stock_code("삼성전자")
            # The failed market was not stored, so the next call fetches again.
            assert api.stock_code("삼성전자") == "005930"

        listing = [r for r in httpx_mock.get_requests() if r.headers.get("api-id") == "ka10099"]
        assert len(listing) == 3

    def test_api_error_payload_is_raised(self, httpx_mock):
        httpx_mock.add_response(url=TOKEN_URL, json={"token": "t", "expires_in": 3600})
        httpx_mock.add_response(
            url=URL, json={"return_code": 1, "return_msg": "[1511:필수 입력 값에 값이 없습니다]"}
        )
        with KiwoomAPI("k", "s", is_mock=True, rate_limit=None) as api:
            with pytest.raises(KiwoomRequestError):
                api.find_stock("삼성")
