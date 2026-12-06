"""모든 REST TR 의 응답 TypedDict — IDE 자동완성·mypy 가 응답 키를 알게 한다.

자동 생성 — 고치지 말 것. ``scripts/build_response_types.py`` 가 TR 카탈로그로 만든다.

``KiwoomAPI`` 의 엔드포인트 메서드는 그대로 ``dict[str, Any]`` 를 돌려준다(기존 코드의 mypy 가
깨지지 않게). 응답 키 타입을 받으려면 :class:`kiwoom_client.typed.TypedKiwoomAPI` 로 만들거나
(메서드마다 이 모듈의 타입을 돌려준다), 한 번만 ``cast`` 한다::

    from kiwoom_client.typed import TypedKiwoomAPI

    api = TypedKiwoomAPI.from_env(is_mock=True)
    resp = api.chart.stock_daily_chart(stk_cd="005930", base_dt="20260326", upd_stkpc_tp="1")
    for bar in resp.get("stk_dt_pole_chart_qry", []):
        bar["cur_prc"]   # str — 숫자는 kiwoom_client.to_number() 로

모든 키는 선택(``total=False``, 키움은 값이 없는 필드를 빼기도 한다)이고 값은 키움이 보내는 그대로
문자열이다(``return_code`` 만 정수). 런타임에는 아무 일도 하지 않는다 — 응답은 언제나
평범한 dict 다. 키가 식별자가 아닌 필드(``250hgst``·``cont-yn``)는 함수형 문법의
``_...Keys`` 에 모아 상속한다.
"""

from __future__ import annotations

from typing import TypedDict

_KiwoomResponseKeys = TypedDict(
    "_KiwoomResponseKeys",
    {
        # 연속조회여부 — "Y" 면 next-key 로 다음 페이지를 부른다
        "cont-yn": str,
        # 연속조회키
        "next-key": str,
    },
    total=False,
)


class KiwoomResponse(_KiwoomResponseKeys, total=False):
    """모든 TR 응답에 붙는 키 — 각 ``...Response`` 가 상속한다."""

    return_code: int
    """결과코드 (0 = 정상)"""
    return_msg: str
    """결과메시지"""


class AccountEvaluationItem(TypedDict, total=False):
    """kt00004 계좌평가현황요청 — ``stk_acnt_evlt_prst`` 목록의 한 줄."""

    stk_cd: str
    """종목코드 — 접두어 1자리 + 종목코드 6자리, 접두어(A: 주식 / J: ELW / Q: ETN)"""
    stk_nm: str
    """종목명"""
    rmnd_qty: str
    """보유수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    avg_prc: str
    """평균단가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    cur_prc: str
    """현재가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    evlt_amt: str
    """평가금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    pl_amt: str
    """손익금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    pl_rt: str
    """손익율 — 단위: %, 소수점 넷째 자리까지 포맷된 백분율"""
    loan_dt: str
    """대출일 — YYYYMMDD"""
    pur_amt: str
    """매입금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    setl_remn: str
    """결제잔고 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    pred_buyq: str
    """전일매수수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    pred_sellq: str
    """전일매도수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tdy_buyq: str
    """금일매수수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tdy_sellq: str
    """금일매도수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""


class AccountEvaluationResponse(KiwoomResponse, total=False):
    """kt00004 계좌평가현황요청 — ``api.account.account_evaluation()`` 응답."""

    acnt_nm: str
    """계좌명"""
    brch_nm: str
    """지점명"""
    entr: str
    """예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    d2_entra: str
    """D+2추정예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tot_est_amt: str
    """유가잔고평가액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    aset_evlt_amt: str
    """예탁자산평가액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tot_pur_amt: str
    """총매입금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    prsm_dpst_aset_amt: str
    """추정예탁자산 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tot_grnt_sella: str
    """매도담보대출금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tdy_lspft_amt: str
    """당일투자원금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    invt_bsamt: str
    """당월투자원금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    lspft_amt: str
    """누적투자원금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tdy_lspft: str
    """당일투자손익 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    lspft2: str
    """당월투자손익 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    lspft: str
    """누적투자손익 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tdy_lspft_rt: str
    """당일손익율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    lspft_ratio: str
    """당월손익율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    lspft_rt: str
    """누적손익율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    stk_acnt_evlt_prst: list[AccountEvaluationItem]
    """종목별계좌평가현황"""


class AccountNumberInquiryResponse(KiwoomResponse, total=False):
    """ka00001 계좌번호조회 — ``api.account.account_number_inquiry()`` 응답."""

    acctNo: str
    """계좌번호 — 10자리 숫자가 출력됩니다. 뒤에 2자리는 당사에서 계좌를 분류하기 위한 값입니다."""


class AccountReturnRateItem(TypedDict, total=False):
    """ka10085 계좌수익률요청 — ``acnt_prft_rt`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원"""
    pur_pric: str
    """매입가 — 단위: 원"""
    pur_amt: str
    """매입금액 — 단위: 원"""
    rmnd_qty: str
    """보유수량 — 단위: 1주"""
    tdy_sel_pl: str
    """당일매도손익 — 단위: 원"""
    tdy_trde_cmsn: str
    """당일매매수수료 — 단위: 원"""
    tdy_trde_tax: str
    """당일매매세금 — 단위: 원"""
    crd_tp: str
    """신용구분"""
    loan_dt: str
    """대출일 — YYYYMMDD, 대출일이 없는 경우 '00000000'로 출력"""
    setl_remn: str
    """결제잔고 — 단위: 원"""
    clrn_alow_qty: str
    """청산가능수량 — 단위: 1주"""
    crd_amt: str
    """신용금액 — 단위: 원"""
    crd_int: str
    """신용이자 — 단위: 원"""
    expr_dt: str
    """만기일 — YYYYMMDD, 만기일이 없는 경우 '00000000'로 출력"""


class AccountReturnRateResponse(KiwoomResponse, total=False):
    """ka10085 계좌수익률요청 — ``api.account.account_return_rate()`` 응답."""

    acnt_prft_rt: list[AccountReturnRateItem]
    """계좌수익률"""


class ComprehensiveTransactionHistoryItem(TypedDict, total=False):
    """kt00015 위탁종합거래내역요청 — ``trst_ovrl_trde_prps_array`` 목록의 한 줄."""

    trde_dt: str
    """거래일자 — YYYYMMDD"""
    trde_no: str
    """거래번호 — 거래번호 9자리"""
    rmrk_nm: str
    """적요명"""
    crd_deal_tp_nm: str
    """신용거래구분명"""
    exct_amt: str
    """정산금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    loan_amt_rpya: str
    """대출금상환 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    fc_trde_amt: str
    """거래금액(외)"""
    fc_exct_amt: str
    """정산금액(외)"""
    entra_remn: str
    """예수금잔고 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crnc_cd: str
    """통화코드"""
    trde_ocr_tp: str
    """거래종류구분 — 1:입출금, 2:펀드, 3:ELS, 4:채권, 5:해외채권, 6:외화RP, 7:외화발행어음"""
    trde_kind_nm: str
    """거래종류명 — 거래종류구분자(trde_ocr_tp)의 한글명"""
    stk_nm: str
    """종목명"""
    trde_amt: str
    """거래금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    trde_agri_tax: str
    """거래및농특세 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    rpy_diffa: str
    """상환차금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    fc_trde_tax: str
    """거래세(외)"""
    dly_sum: str
    """연체합 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    fc_entra: str
    """외화예수금잔고"""
    mdia_tp_nm: str
    """매체구분명"""
    io_tp: str
    """입출구분"""
    io_tp_nm: str
    """입출구분명"""
    orig_deal_no: str
    """원거래번호 — 원 거래가 없는 경우 '000000000'으로 출력"""
    stk_cd: str
    """종목코드 — 접두어 1자리 + 종목코드 6자리, 접두어(A: 주식 / J: ELW / Q: ETN)"""
    trde_qty_jwa_cnt: str
    """거래수량/좌수"""
    cmsn: str
    """수수료 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    int_ls_usfe: str
    """이자/대주이용 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    fc_cmsn: str
    """수수료(외)"""
    fc_dly_sum: str
    """연체합(외)"""
    vlbl_nowrm: str
    """유가금잔"""
    proc_tm: str
    """처리시간 — HH:mm:ss"""
    isin_cd: str
    """ISIN코드"""
    stex_cd: str
    """거래소코드"""
    stex_nm: str
    """거래소명"""
    trde_unit: str
    """거래단가/환율"""
    incm_resi_tax: str
    """소득/주민세 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    loan_dt: str
    """대출일 — YYYYMMDD"""
    uncl_ocr: str
    """미수(원/주)"""
    rpym_sum: str
    """변제합"""
    cntr_dt: str
    """체결일 — YYYYMMDD"""
    rcpy_no: str
    """출납번호"""
    prcsr: str
    """처리자"""
    proc_brch: str
    """처리점"""
    trde_stle: str
    """매매형태"""
    txon_base_pric: str
    """과세기준가"""
    tax_sum_cmsn: str
    """세금수수료합"""
    frgn_pay_txam: str
    """외국납부세액(외)"""
    fc_uncl_ocr: str
    """미수(외)"""
    rpym_sum_fr: str
    """변제합(외)"""
    rcpmnyer: str
    """입금자"""
    trde_prtc_tp: str
    """거래내역구분"""


class ComprehensiveTransactionHistoryResponse(KiwoomResponse, total=False):
    """kt00015 위탁종합거래내역요청 — ``api.account.comprehensive_transaction_history()`` 응답."""

    trst_ovrl_trde_prps_array: list[ComprehensiveTransactionHistoryItem]
    """위탁종합거래내역배열"""


class DailyBalanceReturnRateItem(TypedDict, total=False):
    """ka01690 일별잔고수익률 — ``day_bal_rt`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위 : 원"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    rmnd_qty: str
    """보유 수량 — 단위 : 1주"""
    buy_uv: str
    """매입 단가 — 단위 : 원"""
    buy_wght: str
    """매수비중 — 단위: %, 소수점 첫째 자리까지 포맷된 백분율"""
    evltv_prft: str
    """평가손익 — 단위 : 원"""
    prft_rt: str
    """수익률 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    evlt_amt: str
    """평가금액 — 단위 : 원"""
    evlt_wght: str
    """평가비중 — 단위: %, 소수점 첫째 자리까지 포맷된 백분율"""


class DailyBalanceReturnRateResponse(KiwoomResponse, total=False):
    """ka01690 일별잔고수익률 — ``api.account.daily_balance_return_rate()`` 응답."""

    dt: str
    """일자 — YYYYMMDD"""
    tot_buy_amt: str
    """총 매입가 — 단위 : 원"""
    tot_evlt_amt: str
    """총 평가금액 — 단위 : 원"""
    tot_evltv_prft: str
    """총 평가손익 — 단위 : 원"""
    tot_prft_rt: str
    """수익률 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    dbst_bal: str
    """예수금 — 단위 : 원"""
    day_stk_asst: str
    """추정자산 — 단위 : 원"""
    buy_wght: str
    """현금비중 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    day_bal_rt: list[DailyBalanceReturnRateItem]
    """일별잔고수익률"""


class DailyEstimatedDepositItem(TypedDict, total=False):
    """kt00002 일별추정예탁자산현황요청 — ``daly_prsm_dpst_aset_amt_prst`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    entr: str
    """예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    grnt_use_amt: str
    """담보대출금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_loan: str
    """신용융자금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    ls_grnt: str
    """대주담보금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    repl_amt: str
    """대용금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    prsm_dpst_aset_amt: str
    """추정예탁자산 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    prsm_dpst_aset_amt_bncr_skip: str
    """추정예탁자산수익증권제외 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""


class DailyEstimatedDepositResponse(KiwoomResponse, total=False):
    """kt00002 일별추정예탁자산현황요청 — ``api.account.daily_estimated_deposit()`` 응답."""

    daly_prsm_dpst_aset_amt_prst: list[DailyEstimatedDepositItem]
    """일별추정예탁자산현황"""


class DailyRealizedProfitItem(TypedDict, total=False):
    """ka10074 일자별실현손익요청 — ``dt_rlzt_pl`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    buy_amt: str
    """매수금액 — 단위: 원"""
    sell_amt: str
    """매도금액 — 단위: 원"""
    tdy_sel_pl: str
    """당일매도손익 — 단위: 원"""
    tdy_trde_cmsn: str
    """당일매매수수료 — 단위: 원"""
    tdy_trde_tax: str
    """당일매매세금 — 단위: 원"""


class DailyRealizedProfitResponse(KiwoomResponse, total=False):
    """ka10074 일자별실현손익요청 — ``api.account.daily_realized_profit()`` 응답."""

    tot_buy_amt: str
    """총매수금액 — 단위: 원"""
    tot_sell_amt: str
    """총매도금액 — 단위: 원"""
    rlzt_pl: str
    """실현손익 — 단위: 원"""
    trde_cmsn: str
    """매매수수료 — 단위: 원"""
    trde_tax: str
    """매매세금 — 단위: 원"""
    dt_rlzt_pl: list[DailyRealizedProfitItem]
    """일자별실현손익"""


class DailyReturnDetailResponse(KiwoomResponse, total=False):
    """kt00016 일별계좌수익률상세현황요청 — ``api.account.daily_return_detail()`` 응답."""

    mang_empno: str
    """관리사원번호"""
    mngr_nm: str
    """관리자명"""
    dept_nm: str
    """관리자지점"""
    entr_fr: str
    """예수금_초 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    entr_to: str
    """예수금_말 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    scrt_evlt_amt_fr: str
    """유가증권평가금액_초 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    scrt_evlt_amt_to: str
    """유가증권평가금액_말 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    ls_grnt_fr: str
    """대주담보금_초 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    ls_grnt_to: str
    """대주담보금_말 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_loan_fr: str
    """신용융자금_초 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_loan_to: str
    """신용융자금_말 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    ch_uncla_fr: str
    """현금미수금_초 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    ch_uncla_to: str
    """현금미수금_말 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    krw_asgna_fr: str
    """원화대용금_초 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    krw_asgna_to: str
    """원화대용금_말 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    ls_evlta_fr: str
    """대주평가금_초 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    ls_evlta_to: str
    """대주평가금_말 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    rght_evlta_fr: str
    """권리평가금_초 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    rght_evlta_to: str
    """권리평가금_말 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    loan_amt_fr: str
    """대출금_초 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    loan_amt_to: str
    """대출금_말 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    etc_loana_fr: str
    """기타대여금_초 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    etc_loana_to: str
    """기타대여금_말 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_int_npay_gold_fr: str
    """신용이자미납금_초 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_int_npay_gold_to: str
    """신용이자미납금_말 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_int_fr: str
    """신용이자_초 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_int_to: str
    """신용이자_말 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tot_amt_fr: str
    """순자산액계_초 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tot_amt_to: str
    """순자산액계_말 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    invt_bsamt: str
    """투자원금평잔 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    evltv_prft: str
    """평가손익 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    prft_rt: str
    """수익률 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    tern_rt: str
    """회전율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    termin_tot_trns: str
    """기간내총입금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    termin_tot_pymn: str
    """기간내총출금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    termin_tot_inq: str
    """기간내총입고 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    termin_tot_outq: str
    """기간내총출고 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    futr_repl_sella: str
    """선물대용매도금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    trst_repl_sella: str
    """위탁대용매도금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""


class DepositDetailItem(TypedDict, total=False):
    """kt00001 예수금상세현황요청 — ``stk_entr_prst`` 목록의 한 줄."""

    crnc_cd: str
    """통화코드 — 통화코드 3자리"""
    fx_entr: str
    """외화예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    fc_krw_repl_evlta: str
    """원화대용평가금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    fc_trst_profa: str
    """해외주식증거금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    pymn_alow_amt: str
    """출금가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    pymn_alow_amt_entr: str
    """출금가능금액(예수금) — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    ord_alow_amt_entr: str
    """주문가능금액(예수금) — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    fc_uncla: str
    """외화미수(합계) — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    fc_ch_uncla: str
    """외화현금미수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    dly_amt: str
    """연체료 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d1_fx_entr: str
    """d+1외화예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d2_fx_entr: str
    """d+2외화예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d3_fx_entr: str
    """d+3외화예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d4_fx_entr: str
    """d+4외화예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""


_DepositDetailResponseKeys = TypedDict(
    "_DepositDetailResponseKeys",
    {
        # 20%종목주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자
        "20stk_ord_alow_amt": str,
        # 30%종목주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자
        "30stk_ord_alow_amt": str,
        # 40%종목주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자
        "40stk_ord_alow_amt": str,
        # 100%종목주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자
        "100stk_ord_alow_amt": str,
        # 50%종목주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자
        "50stk_ord_alow_amt": str,
        # 60%종목주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자
        "60stk_ord_alow_amt": str,
    },
    total=False,
)


class DepositDetailResponse(KiwoomResponse, _DepositDetailResponseKeys, total=False):
    """kt00001 예수금상세현황요청 — ``api.account.deposit_detail()`` 응답."""

    entr: str
    """예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    profa_ch: str
    """주식증거금현금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    bncr_profa_ch: str
    """수익증권증거금현금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    nxdy_bncr_sell_exct: str
    """익일수익증권매도정산대금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    fc_stk_krw_repl_set_amt: str
    """해외주식원화대용설정금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crd_grnta_ch: str
    """신용보증금현금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crd_grnt_ch: str
    """신용담보금현금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    add_grnt_ch: str
    """추가담보금현금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    etc_profa: str
    """기타증거금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    uncl_stk_amt: str
    """미수확보금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    shrts_prica: str
    """공매도대금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crd_set_grnta: str
    """신용설정평가금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    chck_ina_amt: str
    """수표입금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    etc_chck_ina_amt: str
    """기타수표입금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crd_grnt_ruse: str
    """신용담보재사용 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    knx_asset_evltv: str
    """코넥스기본예탁금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    elwdpst_evlta: str
    """ELW예탁평가금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crd_ls_rght_frcs_amt: str
    """신용대주권리예정금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    lvlh_join_amt: str
    """생계형가입금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    lvlh_trns_alowa: str
    """생계형입금가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    repl_amt: str
    """대용금평가금액(합계) — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    remn_repl_evlta: str
    """잔고대용평가금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    trst_remn_repl_evlta: str
    """위탁대용잔고평가금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    bncr_remn_repl_evlta: str
    """수익증권대용평가금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    profa_repl: str
    """위탁증거금대용 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crd_grnta_repl: str
    """신용보증금대용 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crd_grnt_repl: str
    """신용담보금대용 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    add_grnt_repl: str
    """추가담보금대용 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    rght_repl_amt: str
    """권리대용금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    pymn_alow_amt: str
    """출금가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    wrap_pymn_alow_amt: str
    """랩출금가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    ord_alow_amt: str
    """주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    bncr_buy_alowa: str
    """수익증권매수가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    ch_uncla: str
    """현금미수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    ch_uncla_dlfe: str
    """현금미수연체료 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    ch_uncla_tot: str
    """현금미수금합계 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crd_int_npay: str
    """신용이자미납 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    int_npay_amt_dlfe: str
    """신용이자미납연체료 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    int_npay_amt_tot: str
    """신용이자미납합계 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    etc_loana: str
    """기타대여금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    etc_loana_dlfe: str
    """기타대여금연체료 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    etc_loan_tot: str
    """기타대여금합계 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    nrpy_loan: str
    """미상환융자금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    loan_sum: str
    """융자금합계 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    ls_sum: str
    """대주금합계 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crd_grnt_rt: str
    """신용담보비율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    mdstrm_usfe: str
    """중도이용료 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    min_ord_alow_yn: str
    """최소주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    loan_remn_evlt_amt: str
    """대출총평가금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    dpst_grntl_remn: str
    """예탁담보대출잔고 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    sell_grntl_remn: str
    """매도담보대출잔고 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d1_entra: str
    """d+1추정예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d1_slby_exct_amt: str
    """d+1매도매수정산금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d1_buy_exct_amt: str
    """d+1매수정산금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d1_out_rep_mor: str
    """d+1미수변제소요금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d1_sel_exct_amt: str
    """d+1매도정산금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d1_pymn_alow_amt: str
    """d+1출금가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d2_entra: str
    """d+2추정예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d2_slby_exct_amt: str
    """d+2매도매수정산금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d2_buy_exct_amt: str
    """d+2매수정산금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d2_out_rep_mor: str
    """d+2미수변제소요금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d2_sel_exct_amt: str
    """d+2매도정산금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d2_pymn_alow_amt: str
    """d+2출금가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    stk_entr_prst: list[DepositDetailItem]
    """종목별예수금"""


class EstimatedAssetResponse(KiwoomResponse, total=False):
    """kt00003 추정자산조회요청 — ``api.account.estimated_asset()`` 응답."""

    prsm_dpst_aset_amt: str
    """추정예탁자산 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""


class EvaluationBalanceDetailItem(TypedDict, total=False):
    """kt00018 계좌평가잔고내역요청 — ``acnt_evlt_remn_indv_tot`` 목록의 한 줄."""

    stk_cd: str
    """종목번호 — 접두어 1자리 + 종목코드 6자리, 접두어(A: 주식 / J: ELW / Q: ETN)"""
    stk_nm: str
    """종목명"""
    evltv_prft: str
    """평가손익 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    prft_rt: str
    """수익률(%) — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    pur_pric: str
    """매입가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    pred_close_pric: str
    """전일종가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    rmnd_qty: str
    """보유수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    trde_able_qty: str
    """매매가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    cur_prc: str
    """현재가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    pred_buyq: str
    """전일매수수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    pred_sellq: str
    """전일매도수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tdy_buyq: str
    """금일매수수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tdy_sellq: str
    """금일매도수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    pur_amt: str
    """매입금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    pur_cmsn: str
    """매입수수료 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    evlt_amt: str
    """평가금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    sell_cmsn: str
    """평가수수료 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tax: str
    """세금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    sum_cmsn: str
    """수수료합 — 매입수수료 + 평가수수료"""
    poss_rt: str
    """보유비중(%) — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    crd_tp: str
    """신용구분"""
    crd_tp_nm: str
    """신용구분명"""
    crd_loan_dt: str
    """대출일 — YYYYMMDD"""


class EvaluationBalanceDetailResponse(KiwoomResponse, total=False):
    """kt00018 계좌평가잔고내역요청 — ``api.account.evaluation_balance_detail()`` 응답."""

    tot_pur_amt: str
    """총매입금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tot_evlt_amt: str
    """총평가금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tot_evlt_pl: str
    """총평가손익금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tot_prft_rt: str
    """총수익률(%) — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    prsm_dpst_aset_amt: str
    """추정예탁자산 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tot_loan_amt: str
    """총대출금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tot_crd_loan_amt: str
    """총융자금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tot_crd_ls_amt: str
    """총대주금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    acnt_evlt_remn_indv_tot: list[EvaluationBalanceDetailItem]
    """계좌평가잔고개별합산"""


class FilledOrdersItem(TypedDict, total=False):
    """ka10076 체결요청 — ``cntr`` 목록의 한 줄."""

    ord_no: str
    """주문번호 — 주문번호 7자리"""
    stk_nm: str
    """종목명"""
    io_tp_nm: str
    """주문구분"""
    ord_pric: str
    """주문가격 — 단위: 원"""
    ord_qty: str
    """주문수량 — 단위: 1주"""
    cntr_pric: str
    """체결가 — 단위: 원"""
    cntr_qty: str
    """체결량 — 단위: 1주"""
    oso_qty: str
    """미체결수량 — 단위: 1주"""
    tdy_trde_cmsn: str
    """당일매매수수료 — 단위: 원"""
    tdy_trde_tax: str
    """당일매매세금 — 단위: 원"""
    ord_stt: str
    """주문상태"""
    trde_tp: str
    """매매구분"""
    orig_ord_no: str
    """원주문번호 — 원 주문이 없는 경우 '0000000'으로 출력"""
    ord_tm: str
    """주문시간 — HHmmss"""
    stk_cd: str
    """종목코드 — 종목코드 6자리"""
    stex_tp: str
    """거래소구분 — 0 : 통합, 1 : KRX, 2 : NXT"""
    stex_tp_txt: str
    """거래소구분텍스트 — 통합,KRX,NXT"""
    sor_yn: str
    """SOR 여부값 — Y,N"""
    stop_pric: str
    """스톱가 — 스톱지정가주문 스톱가"""


class FilledOrdersResponse(KiwoomResponse, total=False):
    """ka10076 체결요청 — ``api.account.filled_orders()`` 응답."""

    cntr: list[FilledOrdersItem]
    """체결"""


class FilledPositionItem(TypedDict, total=False):
    """kt00005 체결잔고요청 — ``stk_cntr_remn`` 목록의 한 줄."""

    crd_tp: str
    """신용구분"""
    loan_dt: str
    """대출일 — YYYMMDD"""
    expr_dt: str
    """만기일 — YYYMMDD"""
    stk_cd: str
    """종목번호 — 접두어 1자리 + 종목코드 6자리, 접두어(A: 주식 / J: ELW / Q: ETN)"""
    stk_nm: str
    """종목명"""
    setl_remn: str
    """결제잔고 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    cur_qty: str
    """현재잔고 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    cur_prc: str
    """현재가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    buy_uv: str
    """매입단가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    pur_amt: str
    """매입금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    evlt_amt: str
    """평가금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    evltv_prft: str
    """평가손익 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    pl_rt: str
    """손익률 — 단위: %, 소수점 넷째 자리까지 포맷된 백분율"""


_FilledPositionResponseKeys = TypedDict(
    "_FilledPositionResponseKeys",
    {
        # 20%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자
        "20ord_alow_amt": str,
        # 30%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자
        "30ord_alow_amt": str,
        # 40%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자
        "40ord_alow_amt": str,
        # 50%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자
        "50ord_alow_amt": str,
        # 60%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자
        "60ord_alow_amt": str,
        # 100%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자
        "100ord_alow_amt": str,
    },
    total=False,
)


class FilledPositionResponse(KiwoomResponse, _FilledPositionResponseKeys, total=False):
    """kt00005 체결잔고요청 — ``api.account.filled_position()`` 응답."""

    entr: str
    """예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    entr_d1: str
    """예수금D+1 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    entr_d2: str
    """예수금D+2 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    pymn_alow_amt: str
    """출금가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    uncl_stk_amt: str
    """미수확보금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    repl_amt: str
    """대용금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    rght_repl_amt: str
    """권리대용금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    ord_alowa: str
    """주문가능현금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    ch_uncla: str
    """현금미수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_int_npay_gold: str
    """신용이자미납금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    etc_loana: str
    """기타대여금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    nrpy_loan: str
    """미상환융자금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_ch: str
    """증거금현금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    repl_profa: str
    """증거금대용 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    stk_buy_tot_amt: str
    """주식매수총액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    evlt_amt_tot: str
    """평가금액합계 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tot_pl_tot: str
    """총손익합계 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tot_pl_rt: str
    """총손익률 — 단위: %, 소수점 넷째 자리까지 포맷된 백분율"""
    tot_re_buy_alowa: str
    """총재매수가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_loan_tot: str
    """신용융자합계 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_loan_ls_tot: str
    """신용융자대주합계 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_grnt_rt: str
    """신용담보비율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    dpst_grnt_use_amt_amt: str
    """예탁담보대출금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    grnt_loan_amt: str
    """매도담보대출금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    stk_cntr_remn: list[FilledPositionItem]
    """종목별체결잔고"""


class GoldSpotBalanceItem(TypedDict, total=False):
    """kt50020 금현물 잔고확인 — ``gold_acnt_evlt_prst`` 목록의 한 줄."""

    stk_cd: str
    """종목코드 — 금 종목 코드"""
    stk_nm: str
    """종목명 — 금 종목 코드 설명"""
    real_qty: str
    """보유수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    avg_prc: str
    """평균단가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    cur_prc: str
    """현재가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    est_amt: str
    """평가금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    est_lspft: str
    """손익금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    est_ratio: str
    """손익율 — 단위: %, 소수점 넷째 자리까지 포맷된 백분율"""
    cmsn: str
    """수수료 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    vlad_tax: str
    """부가가치세 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    book_amt2: str
    """매입금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    pl_prch_prc: str
    """손익분기매입가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    qty: str
    """결제잔고 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    buy_qty: str
    """매수수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    sell_qty: str
    """매도수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    able_qty: str
    """가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""


class GoldSpotBalanceResponse(KiwoomResponse, total=False):
    """kt50020 금현물 잔고확인 — ``api.account.gold_spot_balance()`` 응답."""

    tot_entr: str
    """예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    net_entr: str
    """추정예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tot_est_amt: str
    """잔고평가액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    net_amt: str
    """예탁자산평가액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tot_book_amt2: str
    """총매입금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tot_dep_amt: str
    """추정예탁자산 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    paym_alowa: str
    """출금가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    pl_amt: str
    """실현손익 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    gold_acnt_evlt_prst: list[GoldSpotBalanceItem]
    """금현물계좌평가현황"""


class GoldSpotDepositResponse(KiwoomResponse, total=False):
    """kt50021 금현물 예수금 — ``api.account.gold_spot_deposit()`` 응답."""

    entra: str
    """예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    profa_ch: str
    """증거금현금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    chck_ina_amt: str
    """수표입금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    etc_loan: str
    """기타대여금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    etc_loan_dlfe: str
    """기타대여금연체료 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    etc_loan_tot: str
    """기타대여금합계 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    prsm_entra: str
    """추정예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    buy_exct_amt: str
    """매수정산금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    sell_exct_amt: str
    """매도정산금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    sell_buy_exct_amt: str
    """매도매수정산금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    dly_amt: str
    """미수변제소요금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    prsm_pymn_alow_amt: str
    """추정출금가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    pymn_alow_amt: str
    """출금가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    ord_alow_amt: str
    """주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""


class GoldSpotOrderExecutionItem(TypedDict, total=False):
    """kt50031 금현물 주문체결조회 — ``acnt_ord_cntr_prps_dtl`` 목록의 한 줄."""

    ord_no: str
    """주문번호 — 주문번호 7자리"""
    stk_cd: str
    """종목번호 — 금 종목코드 9자리"""
    trde_tp: str
    """매매구분"""
    crd_tp: str
    """신용구분"""
    ord_qty: str
    """주문수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    ord_uv: str
    """주문단가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    cnfm_qty: str
    """확인수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    acpt_tp: str
    """접수구분"""
    rsrv_tp: str
    """반대여부"""
    ord_tm: str
    """주문시간 — HH:mm:ss"""
    ori_ord: str
    """원주문 — 원 주문이 없는 경우 '0000000'으로 출력"""
    stk_nm: str
    """종목명"""
    io_tp_nm: str
    """주문구분"""
    loan_dt: str
    """대출일 — YYYYMMDD"""
    cntr_qty: str
    """체결수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    cntr_uv: str
    """체결단가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    ord_remnq: str
    """주문잔량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    comm_ord_tp: str
    """통신구분"""
    mdfy_cncl: str
    """정정취소"""
    cnfm_tm: str
    """확인시간 — HH:mm:ss"""
    dmst_stex_tp: str
    """국내거래소구분"""
    cond_uv: str
    """스톱가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""


class GoldSpotOrderExecutionResponse(KiwoomResponse, total=False):
    """kt50031 금현물 주문체결조회 — ``api.account.gold_spot_order_execution()`` 응답."""

    acnt_ord_cntr_prps_dtl: list[GoldSpotOrderExecutionItem]
    """계좌별주문체결내역상세"""


class GoldSpotOrderExecutionAllItem(TypedDict, total=False):
    """kt50030 금현물 주문체결전체조회 — ``acnt_ord_cntr_prst`` 목록의 한 줄."""

    stk_bond_tp: str
    """주식채권구분"""
    ord_no: str
    """주문번호 — 주문번호 7자리"""
    stk_cd: str
    """상품코드 — 금 종목코드 9자리"""
    trde_tp: str
    """매매구분"""
    io_tp_nm: str
    """주문유형구분"""
    ord_qty: str
    """주문수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    ord_uv: str
    """주문단가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    cnfm_qty: str
    """확인수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    data_send_end_tp: str
    """접수구분"""
    mrkt_deal_tp: str
    """시장구분"""
    rsrv_tp: str
    """예약/반대여부"""
    orig_ord_no: str
    """원주문번호 — 원 주문이 없는 경우 '0000000'으로 출력"""
    stk_nm: str
    """종목명"""
    dcd_tp_nm: str
    """결제구분"""
    crd_deal_tp: str
    """신용거래구분"""
    cntr_qty: str
    """체결수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    cntr_uv: str
    """체결단가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    ord_remnq: str
    """미체결수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    comm_ord_tp: str
    """통신구분"""
    mdfy_cncl_tp: str
    """정정취소구분"""
    dmst_stex_tp: str
    """국내거래소구분"""
    cond_uv: str
    """스톱가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""


class GoldSpotOrderExecutionAllResponse(KiwoomResponse, total=False):
    """kt50030 금현물 주문체결전체조회 — ``api.account.gold_spot_order_execution_all()`` 응답."""

    acnt_ord_cntr_prst: list[GoldSpotOrderExecutionAllItem]
    """계좌별주문체결현황"""


class GoldSpotTransactionHistoryItem(TypedDict, total=False):
    """kt50032 금현물 거래내역조회 — ``gold_trde_hist`` 목록의 한 줄."""

    deal_dt: str
    """거래일자 — YYYYMMDD"""
    deal_no: str
    """거래번호 — 거래번호 9자리"""
    rmrk_nm: str
    """적요명"""
    deal_qty: str
    """거래수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    gold_spot_vat: str
    """금현물부가가치세 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    exct_amt: str
    """정산금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    dly_sum: str
    """연체합 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    entra_remn: str
    """예수금잔고 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    mdia_nm: str
    """메체구분명"""
    orig_deal_no: str
    """원거래번호 — 원 주문이 없는 경우 '0000000'으로 출력"""
    stk_nm: str
    """종목명"""
    uv_exrt: str
    """거래단가"""
    cmsn: str
    """수수료 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    uncl_ocr: str
    """미수(원/g) — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    rpym_sum: str
    """변제합 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    spot_remn: str
    """현물잔고 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    proc_time: str
    """처리시간 — HH:mm:ss"""
    rcpy_no: str
    """출납번호 — 출납번호 9자리"""
    stk_cd: str
    """종목코드 — 금 종목 코드"""
    deal_amt: str
    """거래금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tax_tot_amt: str
    """소득/주민세 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    cntr_dt: str
    """체결일 — YYYYMMDD"""
    proc_brch_nm: str
    """처리점"""
    prcsr: str
    """처리자"""


class GoldSpotTransactionHistoryResponse(KiwoomResponse, total=False):
    """kt50032 금현물 거래내역조회 — ``api.account.gold_spot_transaction_history()`` 응답."""

    acnt_print: str
    """계좌번호 — 계좌번호 출력용"""
    gold_trde_hist: list[GoldSpotTransactionHistoryItem]
    """금현물거래내역"""


class GoldSpotUnfilledOrdersItem(TypedDict, total=False):
    """kt50075 금현물 미체결조회 — ``acnt_ord_oso_prst`` 목록의 한 줄."""

    stk_bond_tp: str
    """주식채권구분"""
    ord_no: str
    """주문번호 — 주문번호 7자리"""
    stk_cd: str
    """상품코드 — 금 종목코드 9자리"""
    trde_tp: str
    """매매구분"""
    io_tp_nm: str
    """주문유형구분"""
    ord_qty: str
    """주문수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    ord_uv: str
    """주문단가 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    cnfm_qty: str
    """확인수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    data_send_end_tp: str
    """접수구분"""
    mrkt_deal_tp: str
    """시장구분"""
    rsrv_tp: str
    """예약/반대여부"""
    orig_ord_no: str
    """원주문번호 — 원 주문이 없는 경우 '0000000'으로 출력"""
    stk_nm: str
    """종목명"""
    dcd_tp_nm: str
    """결제구분"""
    crd_deal_tp: str
    """신용거래구분"""
    cntr_qty: str
    """체결수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    cntr_uv: str
    """체결단가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    ord_remnq: str
    """미체결수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    comm_ord_tp: str
    """통신구분"""
    mdfy_cncl_tp: str
    """정정취소구분"""
    dmst_stex_tp: str
    """국내거래소구분"""
    cond_uv: str
    """스톱가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""


class GoldSpotUnfilledOrdersResponse(KiwoomResponse, total=False):
    """kt50075 금현물 미체결조회 — ``api.account.gold_spot_unfilled_orders()`` 응답."""

    acnt_ord_oso_prst: list[GoldSpotUnfilledOrdersItem]
    """계좌별주문미체결현황"""


_MarginDetailResponseKeys = TypedDict(
    "_MarginDetailResponseKeys",
    {
        # 20%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자
        "20ord_alow_amt": str,
        # 30%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자
        "30ord_alow_amt": str,
        # 40%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자
        "40ord_alow_amt": str,
        # 50%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자
        "50ord_alow_amt": str,
        # 60%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자
        "60ord_alow_amt": str,
        # 100%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자
        "100ord_alow_amt": str,
    },
    total=False,
)


class MarginDetailResponse(KiwoomResponse, _MarginDetailResponseKeys, total=False):
    """kt00013 증거금세부내역조회요청 — ``api.account.margin_detail()`` 응답."""

    tdy_reu_objt_amt: str
    """금일재사용대상금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tdy_reu_use_amt: str
    """금일재사용사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tdy_reu_alowa: str
    """금일재사용가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tdy_reu_lmtt_amt: str
    """금일재사용제한금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tdy_reu_alowa_fin: str
    """금일재사용가능금액최종 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    pred_reu_objt_amt: str
    """전일재사용대상금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    pred_reu_use_amt: str
    """전일재사용사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    pred_reu_alowa: str
    """전일재사용가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    pred_reu_lmtt_amt: str
    """전일재사용제한금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    pred_reu_alowa_fin: str
    """전일재사용가능금액최종 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    ch_amt: str
    """현금금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    ch_profa: str
    """현금증거금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    use_pos_ch: str
    """사용가능현금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    ch_use_lmtt_amt: str
    """현금사용제한금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    use_pos_ch_fin: str
    """사용가능현금최종 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    repl_amt_amt: str
    """대용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    repl_profa: str
    """대용증거금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    use_pos_repl: str
    """사용가능대용 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    repl_use_lmtt_amt: str
    """대용사용제한금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    use_pos_repl_fin: str
    """사용가능대용최종 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crd_grnta_ch: str
    """신용보증금현금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crd_grnta_repl: str
    """신용보증금대용 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crd_grnt_ch: str
    """신용담보금현금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crd_grnt_repl: str
    """신용담보금대용 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    uncla: str
    """미수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    ls_grnt_reu_gold: str
    """대주담보금재사용금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tdy_crd_rpya_loss_amt: str
    """금일신용상환손실금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    pred_crd_rpya_loss_amt: str
    """전일신용상환손실금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tdy_ls_rpya_loss_repl_profa: str
    """금일대주상환손실대용증거금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    pred_ls_rpya_loss_repl_profa: str
    """전일대주상환손실대용증거금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    evlt_repl_amt_spg_use_skip: str
    """평가대용금(현물사용제외) — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    evlt_repl_rt: str
    """평가대용비율 — 단위: %, 소수점 일곱번째 자리까지 포맷된 백분율"""
    crd_repl_profa: str
    """신용대용증거금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    ch_ord_repl_profa: str
    """현금주문대용증거금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crd_ord_repl_profa: str
    """신용주문대용증거금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crd_repl_conv_gold: str
    """신용대용환산금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    repl_alowa: str
    """대용가능금액(현금제한) — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    repl_alowa_2: str
    """대용가능금액2(신용제한) — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    ch_repl_lck_gold: str
    """현금대용부족금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crd_repl_lck_gold: str
    """신용대용부족금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    ch_ord_alow_repla: str
    """현금주문가능대용금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    crd_ord_alow_repla: str
    """신용주문가능대용금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d2vexct_entr: str
    """D2가정산예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d2ch_ord_alow_amt: str
    """D2현금주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""


class NextDaySettlementItem(TypedDict, total=False):
    """kt00008 계좌별익일결제예정내역요청 — ``acnt_nxdy_setl_frcs_prps_array`` 목록의 한 줄."""

    seq: str
    """일련번호 — 7자리 숫자"""
    stk_cd: str
    """종목번호 — 접두어 1자리 + 종목코드 6자리, 접두어(A: 주식 / J: ELW / Q: ETN)"""
    loan_dt: str
    """대출일"""
    qty: str
    """수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    engg_amt: str
    """약정금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    cmsn: str
    """수수료 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    incm_tax: str
    """소득세 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    rstx: str
    """농특세 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    stk_nm: str
    """종목명"""
    sell_tp: str
    """매도수구분"""
    unp: str
    """단가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    exct_amt: str
    """정산금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    trde_tax: str
    """거래세 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    resi_tax: str
    """주민세 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_tp: str
    """신용구분"""


class NextDaySettlementResponse(KiwoomResponse, total=False):
    """kt00008 계좌별익일결제예정내역요청 — ``api.account.next_day_settlement()`` 응답."""

    trde_dt: str
    """매매일자 — YYYYMMDD"""
    setl_dt: str
    """결제일자 — YYYYMMDD"""
    sell_amt_sum: str
    """매도정산합 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    buy_amt_sum: str
    """매수정산합 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    acnt_nxdy_setl_frcs_prps_array: list[NextDaySettlementItem]
    """계좌별익일결제예정내역배열"""


class OrderExecutionDetailItem(TypedDict, total=False):
    """kt00007 계좌별주문체결내역상세요청 — ``acnt_ord_cntr_prps_dtl`` 목록의 한 줄."""

    ord_no: str
    """주문번호 — 고유 주문번호 7자리"""
    stk_cd: str
    """종목번호 — 접두어 1자리 + 종목코드 6자리, 접두어(A: 주식 / J: ELW / Q: ETN)"""
    trde_tp: str
    """매매구분"""
    crd_tp: str
    """신용구분"""
    ord_qty: str
    """주문수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    ord_uv: str
    """주문단가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    cnfm_qty: str
    """확인수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    acpt_tp: str
    """접수구분"""
    rsrv_tp: str
    """반대여부"""
    ord_tm: str
    """주문시간 — HH:mm:ss"""
    ori_ord: str
    """원주문"""
    stk_nm: str
    """종목명"""
    io_tp_nm: str
    """주문구분"""
    loan_dt: str
    """대출일 — YYYYMMDD"""
    cntr_qty: str
    """체결수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    cntr_uv: str
    """체결단가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    ord_remnq: str
    """주문잔량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    comm_ord_tp: str
    """통신구분"""
    mdfy_cncl: str
    """정정취소"""
    cnfm_tm: str
    """확인시간 — HH:mm:ss"""
    dmst_stex_tp: str
    """국내거래소구분"""
    cond_uv: str
    """스톱가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""


class OrderExecutionDetailResponse(KiwoomResponse, total=False):
    """kt00007 계좌별주문체결내역상세요청 — ``api.account.order_execution_detail()`` 응답."""

    acnt_ord_cntr_prps_dtl: list[OrderExecutionDetailItem]
    """계좌별주문체결내역상세"""


class OrderExecutionStatusItem(TypedDict, total=False):
    """kt00009 계좌별주문체결현황요청 — ``acnt_ord_cntr_prst_array`` 목록의 한 줄."""

    stk_bond_tp: str
    """주식채권구분"""
    ord_no: str
    """주문번호 — 고유 주문번호 7자리"""
    stk_cd: str
    """종목번호 — 접두어 1자리 + 종목코드 6자리, 접두어(A: 주식 / J: ELW / Q: ETN)"""
    trde_tp: str
    """매매구분"""
    io_tp_nm: str
    """주문유형구분"""
    ord_qty: str
    """주문수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    ord_uv: str
    """주문단가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    cnfm_qty: str
    """확인수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    rsrv_oppo: str
    """예약/반대"""
    cntr_no: str
    """체결번호 — 체결번호 7자리"""
    acpt_tp: str
    """접수구분"""
    orig_ord_no: str
    """원주문번호 — 원 주문이 없는 경우 '0000000'으로 출력"""
    stk_nm: str
    """종목명"""
    setl_tp: str
    """결제구분"""
    crd_deal_tp: str
    """신용거래구분"""
    cntr_qty: str
    """체결수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    cntr_uv: str
    """체결단가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    comm_ord_tp: str
    """통신구분"""
    mdfy_cncl_tp: str
    """정정/취소구분"""
    cntr_tm: str
    """체결시간 — HH:mm:ss"""
    dmst_stex_tp: str
    """국내거래소구분"""
    cond_uv: str
    """스톱가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""


class OrderExecutionStatusResponse(KiwoomResponse, total=False):
    """kt00009 계좌별주문체결현황요청 — ``api.account.order_execution_status()`` 응답."""

    sell_grntl_engg_amt: str
    """매도약정금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    buy_engg_amt: str
    """매수약정금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    engg_amt: str
    """약정금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    acnt_ord_cntr_prst_array: list[OrderExecutionStatusItem]
    """계좌별주문체결현황배열"""


class OrderableQtyByCreditResponse(KiwoomResponse, total=False):
    """kt00012 신용보증금율별주문가능수량조회요청 — ``api.account.orderable_qty_by_credit()``
    응답."""

    stk_assr_rt: str
    """종목보증금율"""
    stk_assr_rt_nm: str
    """종목보증금율명"""
    assr_30ord_alow_amt: str
    """보증금30%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    assr_30ord_alowq: str
    """보증금30%주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    assr_30pred_reu_amt: str
    """보증금30%전일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    assr_30tdy_reu_amt: str
    """보증금30%금일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    assr_40ord_alow_amt: str
    """보증금40%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    assr_40ord_alowq: str
    """보증금40%주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    assr_40pred_reu_amt: str
    """보증금40%전일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    assr_40tdy_reu_amt: str
    """보증금40%금일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    assr_50ord_alow_amt: str
    """보증금50%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    assr_50ord_alowq: str
    """보증금50%주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    assr_50pred_reu_amt: str
    """보증금50%전일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    assr_50tdy_reu_amt: str
    """보증금50%금일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    assr_60ord_alow_amt: str
    """보증금60%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    assr_60ord_alowq: str
    """보증금60%주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    assr_60pred_reu_amt: str
    """보증금60%전일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    assr_60tdy_reu_amt: str
    """보증금60%금일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    entr: str
    """예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    repl_amt: str
    """대용금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    uncla: str
    """미수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    ord_pos_repl: str
    """주문가능대용 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    ord_alowa: str
    """주문가능현금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    out_alowa: str
    """미수가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    out_pos_qty: str
    """미수가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    min_amt: str
    """미수불가금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    min_qty: str
    """미수불가수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""


class OrderableQtyByMarginResponse(KiwoomResponse, total=False):
    """kt00011 증거금율별주문가능수량조회요청 — ``api.account.orderable_qty_by_margin()`` 응답."""

    stk_profa_rt: str
    """종목증거금율 — %가 포함된 백분율 값"""
    profa_rt: str
    """계좌증거금율 — %가 포함된 백분율 값"""
    aplc_rt: str
    """적용증거금율 — %가 포함된 백분율 값"""
    profa_20ord_alow_amt: str
    """증거금20%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_20ord_alowq: str
    """증거금20%주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_20pred_reu_amt: str
    """증거금20%전일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_20tdy_reu_amt: str
    """증거금20%금일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_30ord_alow_amt: str
    """증거금30%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_30ord_alowq: str
    """증거금30%주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_30pred_reu_amt: str
    """증거금30%전일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_30tdy_reu_amt: str
    """증거금30%금일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_40ord_alow_amt: str
    """증거금40%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_40ord_alowq: str
    """증거금40%주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_40pred_reu_amt: str
    """증거금40전일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_40tdy_reu_amt: str
    """증거금40%금일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_50ord_alow_amt: str
    """증거금50%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_50ord_alowq: str
    """증거금50%주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_50pred_reu_amt: str
    """증거금50%전일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_50tdy_reu_amt: str
    """증거금50%금일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_60ord_alow_amt: str
    """증거금60%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_60ord_alowq: str
    """증거금60%주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_60pred_reu_amt: str
    """증거금60%전일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_60tdy_reu_amt: str
    """증거금60%금일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_100ord_alow_amt: str
    """증거금100%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_100ord_alowq: str
    """증거금100%주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_100pred_reu_amt: str
    """증거금100%전일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_100tdy_reu_amt: str
    """증거금100%금일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    min_ord_alow_amt: str
    """미수불가주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    min_ord_alowq: str
    """미수불가주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    min_pred_reu_amt: str
    """미수불가전일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    min_tdy_reu_amt: str
    """미수불가금일재사용금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    entr: str
    """예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    repl_amt: str
    """대용금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    uncla: str
    """미수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    ord_pos_repl: str
    """주문가능대용 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    ord_alowa: str
    """주문가능현금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""


class RealizedProfitByDateItem(TypedDict, total=False):
    """ka10072 일자별종목별실현손익요청_일자 — ``dt_stk_div_rlzt_pl`` 목록의 한 줄."""

    stk_nm: str
    """종목명"""
    cntr_qty: str
    """체결량 — 단위: 1주"""
    buy_uv: str
    """매입단가 — 단위: 원"""
    cntr_pric: str
    """체결가 — 단위: 원"""
    tdy_sel_pl: str
    """당일매도손익 — 단위: 원"""
    pl_rt: str
    """손익율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    stk_cd: str
    """종목코드 — 종목코드 6자리"""
    tdy_trde_cmsn: str
    """당일매매수수료 — 단위: 원"""
    tdy_trde_tax: str
    """당일매매세금 — 단위: 원"""
    wthd_alowa: str
    """인출가능금액 — 단위: 원"""
    loan_dt: str
    """대출일 — YYYYMMDD"""
    crd_tp: str
    """신용구분"""
    stk_cd_1: str
    """종목코드1"""
    tdy_sel_pl_1: str
    """당일매도손익1"""


class RealizedProfitByDateResponse(KiwoomResponse, total=False):
    """ka10072 일자별종목별실현손익요청_일자 — ``api.account.realized_profit_by_date()`` 응답."""

    dt_stk_div_rlzt_pl: list[RealizedProfitByDateItem]
    """일자별종목별실현손익"""


class RealizedProfitByPeriodItem(TypedDict, total=False):
    """ka10073 일자별종목별실현손익요청_기간 — ``dt_stk_rlzt_pl`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    tdy_htssel_cmsn: str
    """당일hts매도수수료 — 단위: 원"""
    stk_nm: str
    """종목명"""
    cntr_qty: str
    """체결량 — 단위: 1주"""
    buy_uv: str
    """매입단가 — 단위: 원"""
    cntr_pric: str
    """체결가 — 단위: 원"""
    tdy_sel_pl: str
    """당일매도손익 — 단위: 원"""
    pl_rt: str
    """손익율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    stk_cd: str
    """종목코드 — 종목코드 6자리"""
    tdy_trde_cmsn: str
    """당일매매수수료 — 단위: 원"""
    tdy_trde_tax: str
    """당일매매세금 — 단위: 원"""
    wthd_alowa: str
    """인출가능금액 — 단위: 원"""
    loan_dt: str
    """대출일 — YYYYMMDD"""
    crd_tp: str
    """신용구분"""


class RealizedProfitByPeriodResponse(KiwoomResponse, total=False):
    """ka10073 일자별종목별실현손익요청_기간 — ``api.account.realized_profit_by_period()`` 응답."""

    dt_stk_rlzt_pl: list[RealizedProfitByPeriodItem]
    """일자별종목별실현손익"""


class TodayAccountStatusResponse(KiwoomResponse, total=False):
    """kt00017 계좌별당일현황요청 — ``api.account.today_account_status()`` 응답."""

    d2_entra: str
    """D+2추정예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_int_npay_gold: str
    """신용이자미납금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    etc_loana: str
    """기타대여금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    gnrl_stk_evlt_amt_d2: str
    """일반주식평가금액D+2 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    dpst_grnt_use_amt_d2: str
    """예탁담보대출금D+2 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_stk_evlt_amt_d2: str
    """예탁담보주식평가금액D+2 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_loan_d2: str
    """신용융자금D+2 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_loan_evlta_d2: str
    """신용융자평가금D+2 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_ls_grnt_d2: str
    """신용대주담보금D+2 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_ls_evlta_d2: str
    """신용대주평가금D+2 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    ina_amt: str
    """입금금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    outa: str
    """출금금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    inq_amt: str
    """입고금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    outq_amt: str
    """출고금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    sell_amt: str
    """매도금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    buy_amt: str
    """매수금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    cmsn: str
    """수수료 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tax: str
    """세금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    stk_pur_cptal_loan_amt: str
    """주식매입자금대출금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    rp_evlt_amt: str
    """RP평가금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    bd_evlt_amt: str
    """채권평가금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    elsevlt_amt: str
    """ELS평가금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_int_amt: str
    """신용이자금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    sel_prica_grnt_loan_int_amt_amt: str
    """매도대금담보대출이자금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    dvida_amt: str
    """배당금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""


class TodayRealizedProfitDetailItem(TypedDict, total=False):
    """ka10077 당일실현손익상세요청 — ``tdy_rlzt_pl_dtl`` 목록의 한 줄."""

    stk_nm: str
    """종목명"""
    cntr_qty: str
    """체결량 — 단위: 1주"""
    buy_uv: str
    """매입단가 — 단위: 원"""
    cntr_pric: str
    """체결가 — 단위: 원"""
    tdy_sel_pl: str
    """당일매도손익 — 단위: 원"""
    pl_rt: str
    """손익율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    tdy_trde_cmsn: str
    """당일매매수수료 — 단위: 원"""
    tdy_trde_tax: str
    """당일매매세금 — 단위: 원"""
    stk_cd: str
    """종목코드"""


class TodayRealizedProfitDetailResponse(KiwoomResponse, total=False):
    """ka10077 당일실현손익상세요청 — ``api.account.today_realized_profit_detail()`` 응답."""

    tdy_rlzt_pl: str
    """당일실현손익 — 단위: 원"""
    tdy_rlzt_pl_dtl: list[TodayRealizedProfitDetailItem]
    """당일실현손익상세"""


class TodayTradingJournalItem(TypedDict, total=False):
    """ka10170 당일매매일지요청 — ``tdy_trde_diary`` 목록의 한 줄."""

    stk_nm: str
    """종목명"""
    buy_avg_pric: str
    """매수평균가 — 단위: 원"""
    buy_qty: str
    """매수수량 — 단위: 1주"""
    sel_avg_pric: str
    """매도평균가 — 단위: 원"""
    sell_qty: str
    """매도수량 — 단위: 1주"""
    cmsn_alm_tax: str
    """수수료_제세금 — 단위: 원"""
    pl_amt: str
    """손익금액 — 단위: 원"""
    sell_amt: str
    """매도금액 — 단위: 원"""
    buy_amt: str
    """매수금액 — 단위: 원"""
    prft_rt: str
    """수익률 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    stk_cd: str
    """종목코드"""


class TodayTradingJournalResponse(KiwoomResponse, total=False):
    """ka10170 당일매매일지요청 — ``api.account.today_trading_journal()`` 응답."""

    tot_sell_amt: str
    """총매도금액 — 단위: 원"""
    tot_buy_amt: str
    """총매수금액 — 단위: 원"""
    tot_cmsn_tax: str
    """총수수료_세금 — 단위: 원"""
    tot_exct_amt: str
    """총정산금액 — 단위: 원"""
    tot_pl_amt: str
    """총손익금액 — 단위: 원"""
    tot_prft_rt: str
    """총수익률 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    tdy_trde_diary: list[TodayTradingJournalItem]
    """당일매매일지"""


class UnfilledOrdersItem(TypedDict, total=False):
    """ka10075 미체결요청 — ``oso`` 목록의 한 줄."""

    acnt_no: str
    """계좌번호 — 고유 계좌번호 10자리 숫자"""
    ord_no: str
    """주문번호 — 고유 주문번호 7자리 숫자"""
    mang_empno: str
    """관리사번"""
    stk_cd: str
    """종목코드"""
    tsk_tp: str
    """업무구분"""
    ord_stt: str
    """주문상태"""
    stk_nm: str
    """종목명"""
    ord_qty: str
    """주문수량 — 단위: 1주"""
    ord_pric: str
    """주문가격 — 단위: 원"""
    oso_qty: str
    """미체결수량 — 단위: 1주"""
    cntr_tot_amt: str
    """체결누계금액 — 단위: 원"""
    orig_ord_no: str
    """원주문번호 — 원 주문이 없는 경우 '0000000'으로 출력"""
    io_tp_nm: str
    """주문구분"""
    trde_tp: str
    """매매구분"""
    tm: str
    """시간 — 주문 시간, HHmmss"""
    cntr_no: str
    """체결번호"""
    cntr_pric: str
    """체결가 — 단위: 원"""
    cntr_qty: str
    """체결량 — 단위: 1주"""
    cur_prc: str
    """현재가"""
    sel_bid: str
    """매도호가 — 단위: 원, 현재 첫번째 매도호가"""
    buy_bid: str
    """매수호가 — 단위: 원, 현재 첫번째 매수호가"""
    unit_cntr_pric: str
    """단위체결가 — 단위: 원"""
    unit_cntr_qty: str
    """단위체결량 — 단위: 1주"""
    tdy_trde_cmsn: str
    """당일매매수수료 — 단위: 원"""
    tdy_trde_tax: str
    """당일매매세금 — 단위: 원"""
    ind_invsr: str
    """개인투자자"""
    stex_tp: str
    """거래소구분 — 0 : 통합, 1 : KRX, 2 : NXT"""
    stex_tp_txt: str
    """거래소구분텍스트 — 통합,KRX,NXT"""
    sor_yn: str
    """SOR 여부값 — Y,N"""
    stop_pric: str
    """스톱가 — 스톱지정가주문 스톱가"""


class UnfilledOrdersResponse(KiwoomResponse, total=False):
    """ka10075 미체결요청 — ``api.account.unfilled_orders()`` 응답."""

    oso: list[UnfilledOrdersItem]
    """미체결"""


class UnfilledSplitOrderDetailItem(TypedDict, total=False):
    """ka10088 미체결 분할주문 상세 — ``osop`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    ord_no: str
    """주문번호 — 주문번호 7자리"""
    ord_qty: str
    """주문수량 — 단위: 1주"""
    ord_pric: str
    """주문가격 — 단위: 원"""
    osop_qty: str
    """미체결수량 — 단위: 1주"""
    io_tp_nm: str
    """주문구분"""
    trde_tp: str
    """매매구분"""
    sell_tp: str
    """매도/수 구분"""
    cntr_qty: str
    """체결량 — 단위: 1주"""
    ord_stt: str
    """주문상태"""
    cur_prc: str
    """현재가 — 단위: 원"""
    stex_tp: str
    """거래소구분 — 0 : 통합, 1 : KRX, 2 : NXT"""
    stex_tp_txt: str
    """거래소구분텍스트 — 통합,KRX,NXT"""


class UnfilledSplitOrderDetailResponse(KiwoomResponse, total=False):
    """ka10088 미체결 분할주문 상세 — ``api.account.unfilled_split_order_detail()`` 응답."""

    osop: list[UnfilledSplitOrderDetailItem]
    """미체결분할주문리스트"""


class WithdrawableAmountResponse(KiwoomResponse, total=False):
    """kt00010 주문인출가능금액요청 — ``api.account.withdrawable_amount()`` 응답."""

    profa_20ord_alow_amt: str
    """증거금20%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_20ord_alowq: str
    """증거금20%주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    profa_30ord_alow_amt: str
    """증거금30%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_30ord_alowq: str
    """증거금30%주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    profa_40ord_alow_amt: str
    """증거금40%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_40ord_alowq: str
    """증거금40%주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    profa_50ord_alow_amt: str
    """증거금50%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_50ord_alowq: str
    """증거금50%주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    profa_60ord_alow_amt: str
    """증거금60%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_60ord_alowq: str
    """증거금60%주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    profa_rdex_60ord_alow_amt: str
    """증거금감면60%주문가능금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_rdex_60ord_alowq: str
    """증거금감면60%주문가능수 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    profa_100ord_alow_amt: str
    """증거금100%주문가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_100ord_alowq: str
    """증거금100%주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 10자리 숫자"""
    pred_reu_alowa: str
    """전일재사용가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tdy_reu_alowa: str
    """금일재사용가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    entr: str
    """예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    repl_amt: str
    """대용금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    uncla: str
    """미수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    ord_pos_repl: str
    """주문가능대용 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    ord_alowa: str
    """주문가능현금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    wthd_alowa: str
    """인출가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    nxdy_wthd_alowa: str
    """익일인출가능금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    pur_amt: str
    """매입금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    cmsn: str
    """수수료 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    pur_exct_amt: str
    """매입정산금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    d2entra: str
    """D2추정예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profa_rdex_aplc_tp: str
    """증거금감면적용구분 — 0:일반,1:60%감면"""


_BasicStockInfoResponseKeys = TypedDict(
    "_BasicStockInfoResponseKeys",
    {
        # 250최고 — 단위: 원, 부호가 포함된 숫자
        "250hgst": str,
        # 250최저 — 단위: 원, 부호가 포함된 숫자
        "250lwst": str,
        # 250최고가일 — YYYYMMDD
        "250hgst_pric_dt": str,
        # 250최고가대비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율
        "250hgst_pric_pre_rt": str,
        # 250최저가일 — YYYYMMDD
        "250lwst_pric_dt": str,
        # 250최저가대비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율
        "250lwst_pric_pre_rt": str,
    },
    total=False,
)


class BasicStockInfoResponse(KiwoomResponse, _BasicStockInfoResponseKeys, total=False):
    """ka10001 주식기본정보요청 — ``api.stock_info.basic_stock_info()`` 응답."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    setl_mm: str
    """결산월"""
    fav: str
    """액면가 — 단위: 원"""
    cap: str
    """자본금 — 단위: 억원"""
    flo_stk: str
    """상장주식 — 단위: 천원"""
    crd_rt: str
    """신용비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    oyr_hgst: str
    """연중최고 — 단위: 원, 부호가 포함된 숫자"""
    oyr_lwst: str
    """연중최저 — 단위: 원, 부호가 포함된 숫자"""
    mac: str
    """시가총액 — 단위: 억원"""
    mac_wght: str
    """시가총액비중"""
    for_exh_rt: str
    """외인소진률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    repl_pric: str
    """대용가 — 단위: 원"""
    per: str
    """PER — [ 주의 ] PER, ROE 값들은 외부벤더사에서 제공되는 데이터이며 일주일에 한번 또는 실적발표
    시즌에 업데이트 됨"""
    eps: str
    """EPS"""
    roe: str
    """ROE — [ 주의 ] PER, ROE 값들은 외부벤더사에서 제공되는 데이터이며 일주일에 한번 또는 실적발표
    시즌에 업데이트 됨"""
    pbr: str
    """PBR"""
    ev: str
    """EV"""
    bps: str
    """BPS"""
    sale_amt: str
    """매출액 — 단위: 억원"""
    bus_pro: str
    """영업이익 — 단위: 억원"""
    cup_nga: str
    """당기순이익 — 단위: 억원"""
    high_pric: str
    """고가 — 단위: 원, 부호가 포함된 숫자"""
    open_pric: str
    """시가 — 단위: 원, 부호가 포함된 숫자"""
    low_pric: str
    """저가 — 단위: 원, 부호가 포함된 숫자"""
    upl_pric: str
    """상한가 — 단위: 원, 부호가 포함된 숫자"""
    lst_pric: str
    """하한가 — 단위: 원, 부호가 포함된 숫자"""
    base_pric: str
    """기준가 — 단위: 원"""
    exp_cntr_pric: str
    """예상체결가"""
    exp_cntr_qty: str
    """예상체결수량"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    trde_pre: str
    """거래대비 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    fav_unit: str
    """액면가단위"""
    dstr_stk: str
    """유통주식 — 단위: 1주"""
    dstr_rt: str
    """유통비율 — 단위: %, 부호 포함 소수점 첫째 자리까지 포맷된 백분율"""


class ChangeRateVsOpeningItem(TypedDict, total=False):
    """ka10028 시가대비등락률요청 — ``open_pric_pre_flu_rt`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    open_pric: str
    """시가 — 단위: 원, 부호가 포함된 숫자"""
    high_pric: str
    """고가 — 단위: 원, 부호가 포함된 숫자"""
    low_pric: str
    """저가 — 단위: 원, 부호가 포함된 숫자"""
    open_pric_pre: str
    """시가대비 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    now_trde_qty: str
    """현재거래량 — 단위: 1주"""
    cntr_str: str
    """체결강도 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""


class ChangeRateVsOpeningResponse(KiwoomResponse, total=False):
    """ka10028 시가대비등락률요청 — ``api.stock_info.change_rate_vs_opening()`` 응답."""

    open_pric_pre_flu_rt: list[ChangeRateVsOpeningItem]
    """시가대비등락률"""


class CreditTradingTrendItem(TypedDict, total=False):
    """ka10013 신용매매동향요청 — ``crd_trde_trend`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    new: str
    """신규 — 융자단위: 백만원, 대주단위: 백만주"""
    rpya: str
    """상환 — 융자단위: 백만원, 대주단위: 백만주"""
    remn: str
    """잔고 — 융자단위: 백만원, 대주단위: 백만주"""
    amt: str
    """금액 — 융자단위: 백만원, 대주단위: 백만주"""
    pre: str
    """대비 — 융자단위: 백만원, 대주단위: 백만주, 부호가 포함된 숫자"""
    shr_rt: str
    """공여율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    remn_rt: str
    """잔고율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class CreditTradingTrendResponse(KiwoomResponse, total=False):
    """ka10013 신용매매동향요청 — ``api.stock_info.credit_trading_trend()`` 응답."""

    crd_trde_trend: list[CreditTradingTrendItem]
    """신용매매동향"""


class DailyTradingByInvestorItem(TypedDict, total=False):
    """ka10058 투자자별일별매매종목요청 — ``invsr_daly_trde_stk`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    netslmt_qty: str
    """순매도수량 — 단위: 1주, 부호가 포함된 숫자"""
    netslmt_amt: str
    """순매도금액 — 단위: 원, 부호가 포함된 숫자"""
    prsm_avg_pric: str
    """추정평균가 — 단위: 원"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    avg_pric_pre: str
    """평균가대비 — 단위: 원, 부호가 포함된 숫자"""
    pre_rt: str
    """대비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    dt_trde_qty: str
    """기간거래량 — 단위: 1주"""


class DailyTradingByInvestorResponse(KiwoomResponse, total=False):
    """ka10058 투자자별일별매매종목요청 — ``api.stock_info.daily_trading_by_investor()`` 응답."""

    invsr_daly_trde_stk: list[DailyTradingByInvestorItem]
    """투자자별일별매매종목"""


class DailyTransactionDetailItem(TypedDict, total=False):
    """ka10015 일별거래상세요청 — ``daly_trde_dtl`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    close_pric: str
    """종가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    trde_prica: str
    """거래대금 — 단위: 백만원"""
    bf_mkrt_trde_qty: str
    """장전거래량 — 단위: 1주"""
    bf_mkrt_trde_wght: str
    """장전거래비중 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    opmr_trde_qty: str
    """장중거래량 — 단위: 1주"""
    opmr_trde_wght: str
    """장중거래비중 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    af_mkrt_trde_qty: str
    """장후거래량 — 단위: 1주"""
    af_mkrt_trde_wght: str
    """장후거래비중 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    tot_3: str
    """합계3"""
    prid_trde_qty: str
    """기간중거래량"""
    cntr_str: str
    """체결강도"""
    for_poss: str
    """외인보유"""
    for_wght: str
    """외인비중"""
    for_netprps: str
    """외인순매수"""
    orgn_netprps: str
    """기관순매수"""
    ind_netprps: str
    """개인순매수"""
    frgn: str
    """외국계"""
    crd_remn_rt: str
    """신용잔고율"""
    prm: str
    """프로그램"""
    bf_mkrt_trde_prica: str
    """장전거래대금 — 단위: 백만원"""
    bf_mkrt_trde_prica_wght: str
    """장전거래대금비중 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    opmr_trde_prica: str
    """장중거래대금 — 단위: 백만원"""
    opmr_trde_prica_wght: str
    """장중거래대금비중 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    af_mkrt_trde_prica: str
    """장후거래대금 — 단위: 백만원"""
    af_mkrt_trde_prica_wght: str
    """장후거래대금비중 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class DailyTransactionDetailResponse(KiwoomResponse, total=False):
    """ka10015 일별거래상세요청 — ``api.stock_info.daily_transaction_detail()`` 응답."""

    daly_trde_dtl: list[DailyTransactionDetailItem]
    """일별거래상세"""


class ExecutionInfoItem(TypedDict, total=False):
    """ka10003 체결정보요청 — ``cntr_infr`` 목록의 한 줄."""

    tm: str
    """시간 — HHmmss"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    pre_rt: str
    """대비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    pri_sel_bid_unit: str
    """우선매도호가단위 — 단위: 원, 부호가 포함된 숫자"""
    pri_buy_bid_unit: str
    """우선매수호가단위 — 단위: 원, 부호가 포함된 숫자"""
    cntr_trde_qty: str
    """체결거래량 — 단위: 1주, 부호가 포함된 숫자"""
    sign: str
    """sign — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    acc_trde_prica: str
    """누적거래대금 — 단위: 원"""
    cntr_str: str
    """체결강도 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    stex_tp: str
    """거래소구분 — KRX , NXT , 통합"""


class ExecutionInfoResponse(KiwoomResponse, total=False):
    """ka10003 체결정보요청 — ``api.stock_info.execution_info()`` 응답."""

    cntr_infr: list[ExecutionInfoItem]
    """체결정보"""


class HighLowPerItem(TypedDict, total=False):
    """ka10026 고저PER요청 — ``high_low_per`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    per: str
    """PER"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    now_trde_qty: str
    """현재거래량 — 단위: 1주"""
    sel_bid: str
    """매도호가 — 단위: 원, 부호가 포함된 숫자"""


class HighLowPerResponse(KiwoomResponse, total=False):
    """ka10026 고저PER요청 — ``api.stock_info.high_low_per()`` 응답."""

    high_low_per: list[HighLowPerItem]
    """고저PER"""


class IndustryCodeListItem(TypedDict, total=False):
    """ka10101 업종코드 리스트 — ``list`` 목록의 한 줄."""

    marketCode: str
    """시장구분코드"""
    code: str
    """코드"""
    name: str
    """업종명"""
    group: str
    """그룹"""


class IndustryCodeListResponse(KiwoomResponse, total=False):
    """ka10101 업종코드 리스트 — ``api.stock_info.industry_code_list()`` 응답."""

    list: list[IndustryCodeListItem]
    """업종코드리스트"""


class InvestorInstitutionAggregateItem(TypedDict, total=False):
    """ka10061 종목별투자자기관별합계요청 — ``stk_invsr_orgn_tot`` 목록의 한 줄."""

    ind_invsr: str
    """개인투자자 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    frgnr_invsr: str
    """외국인투자자 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    orgn: str
    """기관계 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    fnnc_invt: str
    """금융투자 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    insrnc: str
    """보험 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    invtrt: str
    """투신 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    etc_fnnc: str
    """기타금융 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    bank: str
    """은행 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    penfnd_etc: str
    """연기금등 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    samo_fund: str
    """사모펀드 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    natn: str
    """국가"""
    etc_corp: str
    """기타법인 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    natfor: str
    """내외국인 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""


class InvestorInstitutionAggregateResponse(KiwoomResponse, total=False):
    """ka10061 종목별투자자기관별합계요청 — ``api.stock_info.investor_institution_aggregate()``
    응답."""

    stk_invsr_orgn_tot: list[InvestorInstitutionAggregateItem]
    """종목별투자자기관별합계"""


class InvestorInstitutionByStockItem(TypedDict, total=False):
    """ka10059 종목별투자자기관별요청 — ``stk_invsr_orgn`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 우측 2자리 소수점자리수"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    acc_trde_prica: str
    """누적거래대금 — 단위: 백만원"""
    ind_invsr: str
    """개인투자자 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    frgnr_invsr: str
    """외국인투자자 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    orgn: str
    """기관계 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    fnnc_invt: str
    """금융투자 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    insrnc: str
    """보험 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    invtrt: str
    """투신 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    etc_fnnc: str
    """기타금융 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    bank: str
    """은행 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    penfnd_etc: str
    """연기금등 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    samo_fund: str
    """사모펀드 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    natn: str
    """국가"""
    etc_corp: str
    """기타법인 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""
    natfor: str
    """내외국인 — 금액 단위: 백만원, 수량 단위: 1000주 혹은 1주(unit_tp값으로 설정)"""


class InvestorInstitutionByStockResponse(KiwoomResponse, total=False):
    """ka10059 종목별투자자기관별요청 — ``api.stock_info.investor_institution_by_stock()`` 응답."""

    stk_invsr_orgn: list[InvestorInstitutionByStockItem]
    """종목별투자자기관별"""


class MarginLoanAvailableStocksItem(TypedDict, total=False):
    """kt20016 신용융자 가능종목요청 — ``crd_loan_pos_stk`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    crd_assr_rt: str
    """신용보증금율 — %가 포함된 백분율"""
    repl_pric: str
    """대용가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    pred_close_pric: str
    """전일종가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    crd_limit_over_yn: str
    """신용한도초과여부 — Y, N"""
    crd_limit_over_txt: str
    """신용한도초과 — N:공란,Y:회사한도 초과"""


class MarginLoanAvailableStocksResponse(KiwoomResponse, total=False):
    """kt20016 신용융자 가능종목요청 — ``api.stock_info.margin_loan_available_stocks()`` 응답."""

    crd_loan_able: str
    """신용융자가능여부"""
    crd_loan_pos_stk: list[MarginLoanAvailableStocksItem]
    """신용융자가능종목"""


class MarginLoanInquiryResponse(KiwoomResponse, total=False):
    """kt20017 신용융자 가능문의 — ``api.stock_info.margin_loan_inquiry()`` 응답."""

    crd_alow_yn: str
    """신용가능여부"""


class MemberCompanyListItem(TypedDict, total=False):
    """ka10102 회원사 리스트 — ``list`` 목록의 한 줄."""

    code: str
    """코드"""
    name: str
    """업종명"""
    gb: str
    """구분"""


class MemberCompanyListResponse(KiwoomResponse, total=False):
    """ka10102 회원사 리스트 — ``api.stock_info.member_company_list()`` 응답."""

    list: list[MemberCompanyListItem]
    """회원사코드리스트"""


class NearHighLowItem(TypedDict, total=False):
    """ka10018 고저가근접요청 — ``high_low_pric_alacc`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    sel_bid: str
    """매도호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_bid: str
    """매수호가 — 단위: 원, 부호가 포함된 숫자"""
    tdy_high_pric: str
    """당일고가 — 단위: 원, 부호가 포함된 숫자"""
    tdy_low_pric: str
    """당일저가 — 단위: 원, 부호가 포함된 숫자"""


class NearHighLowResponse(KiwoomResponse, total=False):
    """ka10018 고저가근접요청 — ``api.stock_info.near_high_low()`` 응답."""

    high_low_pric_alacc: list[NearHighLowItem]
    """고저가근접"""


class NewHighLowItem(TypedDict, total=False):
    """ka10016 신고저가요청 — ``ntl_pric`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    pred_trde_qty_pre_rt: str
    """전일거래량대비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_bid: str
    """매도호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_bid: str
    """매수호가 — 단위: 원, 부호가 포함된 숫자"""
    high_pric: str
    """고가 — 단위: 원"""
    low_pric: str
    """저가 — 단위: 원"""


class NewHighLowResponse(KiwoomResponse, total=False):
    """ka10016 신고저가요청 — ``api.stock_info.new_high_low()`` 응답."""

    ntl_pric: list[NewHighLowItem]
    """신고저가"""


class ProgramBuyTop50Item(TypedDict, total=False):
    """ka90003 프로그램순매수상위50요청 — ``prm_netprps_upper_50`` 목록의 한 줄."""

    rank: str
    """순위"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    flu_sig: str
    """등락기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    prm_sell_amt: str
    """프로그램매도금액 — 단위: 백만원"""
    prm_buy_amt: str
    """프로그램매수금액 — 단위: 백만원"""
    prm_netprps_amt: str
    """프로그램순매수금액 — 단위: 백만원"""


class ProgramBuyTop50Response(KiwoomResponse, total=False):
    """ka90003 프로그램순매수상위50요청 — ``api.stock_info.program_buy_top50()`` 응답."""

    prm_netprps_upper_50: list[ProgramBuyTop50Item]
    """프로그램순매수상위50"""


class ProgramTradingByStockItem(TypedDict, total=False):
    """ka90004 종목별프로그램매매현황요청 — ``stk_prm_trde_prst`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    flu_sig: str
    """등락기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    buy_cntr_qty: str
    """매수체결수량 — 단위: 1000주"""
    buy_cntr_amt: str
    """매수체결금액 — 단위: 백만원"""
    sel_cntr_qty: str
    """매도체결수량 — 단위: 1000주"""
    sel_cntr_amt: str
    """매도체결금액 — 단위: 백만원"""
    netprps_prica: str
    """순매수대금 — 단위: 백만원"""
    all_trde_rt: str
    """전체거래비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class ProgramTradingByStockResponse(KiwoomResponse, total=False):
    """ka90004 종목별프로그램매매현황요청 — ``api.stock_info.program_trading_by_stock()`` 응답."""

    tot_1: str
    """매수체결수량합계 — 단위: 1000주, 매수체결수량합계"""
    tot_2: str
    """매수체결금액합계 — 단위: 백만원, 매수체결금액합계"""
    tot_3: str
    """매도체결수량합계 — 단위: 1000주, 매도체결수량합계"""
    tot_4: str
    """매도체결금액합계 — 단위: 백만원, 매도체결금액합계"""
    tot_5: str
    """순매수대금합계 — 단위: 백만원, 순매수대금합계"""
    tot_6: str
    """합계6"""
    stk_prm_trde_prst: list[ProgramTradingByStockItem]
    """종목별프로그램매매현황"""


class RapidPriceChangeItem(TypedDict, total=False):
    """ka10019 가격급등락요청 — ``pric_jmpflu`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_cls: str
    """종목분류"""
    stk_nm: str
    """종목명"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    base_pric: str
    """기준가 — 단위: 원"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    base_pre: str
    """기준대비 — 단위: 원"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    jmp_rt: str
    """급등률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class RapidPriceChangeResponse(KiwoomResponse, total=False):
    """ka10019 가격급등락요청 — ``api.stock_info.rapid_price_change()`` 응답."""

    pric_jmpflu: list[RapidPriceChangeItem]
    """가격급등락"""


class RealtimeStockInquiryRankItem(TypedDict, total=False):
    """ka00198 실시간종목조회순위 — ``item_inq_rank`` 목록의 한 줄."""

    stk_nm: str
    """종목명"""
    bigd_rank: str
    """빅데이터 순위 — 0: 순위 변동 없음"""
    rank_chg: str
    """순위 등락 — 순위 변동 없음(rank_chg=0)인 경우 빈값('') 출력"""
    rank_chg_sign: str
    """순위 등락 부호 — 순위상승: +, 순위하락: -, 순위변동없음: '"""
    past_curr_prc: str
    """과거 현재가 — 기준 시점 주가, 부호가 포함된 원화 값"""
    base_comp_sign: str
    """기준가 대비 부호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    base_comp_chgr: str
    """기준가 대비 등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    prev_base_sign: str
    """직전 기준 대비 부호"""
    prev_base_chgr: str
    """직전 기준 대비 등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    dt: str
    """일자 — 기준 일자, YYYYMMDD"""
    tm: str
    """시간 — 기준 시간, HHmmss"""
    stk_cd: str
    """종목코드"""


class RealtimeStockInquiryRankResponse(KiwoomResponse, total=False):
    """ka00198 실시간종목조회순위 — ``api.stock_info.realtime_stock_inquiry_rank()`` 응답."""

    item_inq_rank: list[RealtimeStockInquiryRankItem]
    """실시간종목조회순위"""


class StockInfoInquiryResponse(KiwoomResponse, total=False):
    """ka10100 종목정보 조회 — ``api.stock_info.stock_info_inquiry()`` 응답."""

    code: str
    """종목코드 — 단축코드"""
    name: str
    """종목명"""
    listCount: str
    """상장주식수 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 16자리 숫자"""
    auditInfo: str
    """감리구분"""
    regDay: str
    """상장일 — YYYYMMDD"""
    lastPrice: str
    """전일종가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 8자리 숫자"""
    state: str
    """종목상태"""
    marketCode: str
    """시장구분코드"""
    marketName: str
    """시장명"""
    upName: str
    """업종명"""
    upSizeName: str
    """회사크기분류"""
    companyClassName: str
    """회사분류 — 코스닥만 존재함"""
    orderWarning: str
    """투자유의종목여부 — 0: 해당없음, 2: 정리매매, 3: 단기과열, 4: 투자위험, 5: 투자경과, 1:
    ETF투자주의요망(ETF인 경우만 전달"""
    nxtEnable: str
    """NXT가능여부 — Y: 가능"""


class StockInfoListItem(TypedDict, total=False):
    """ka10099 종목정보 리스트 — ``list`` 목록의 한 줄."""

    code: str
    """종목코드 — 단축코드"""
    name: str
    """종목명"""
    listCount: str
    """상장주식수 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 16자리 숫자"""
    auditInfo: str
    """감리구분"""
    regDay: str
    """상장일 — YYYYMMDD"""
    lastPrice: str
    """전일종가 — 단위: 원, 좌측 0-padding 처리된 부호 포함 8자리 숫자"""
    state: str
    """종목상태"""
    marketCode: str
    """시장구분코드"""
    marketName: str
    """시장명"""
    upName: str
    """업종명"""
    upSizeName: str
    """회사크기분류"""
    orderWarning: str
    """투자유의종목여부 — 0: 해당없음, 2: 정리매매, 3: 단기과열, 4: 투자위험, 5: 투자경과, 1:
    ETF투자주의요망(ETF인 경우만 전달"""
    companyClassName: str
    """회사분류 — 코스닥만 존재함"""
    nxtEnable: str
    """NXT가능여부 — Y: 가능"""


class StockInfoListResponse(KiwoomResponse, total=False):
    """ka10099 종목정보 리스트 — ``api.stock_info.stock_info_list()`` 응답."""

    list: list[StockInfoListItem]
    """종목리스트"""


class StockTradingAgentResponse(KiwoomResponse, total=False):
    """ka10002 주식거래원요청 — ``api.stock_info.stock_trading_agent()`` 응답."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    flu_smbol: str
    """등락부호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    base_pric: str
    """기준가 — 단위: 원"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_trde_ori_nm_1: str
    """매도거래원명1"""
    sel_trde_ori_1: str
    """매도거래원1"""
    sel_trde_qty_1: str
    """매도거래량1 — 단위: 1주, 부호가 포함된 숫자"""
    buy_trde_ori_nm_1: str
    """매수거래원명1"""
    buy_trde_ori_1: str
    """매수거래원1"""
    buy_trde_qty_1: str
    """매수거래량1 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_nm_2: str
    """매도거래원명2"""
    sel_trde_ori_2: str
    """매도거래원2"""
    sel_trde_qty_2: str
    """매도거래량2 — 단위: 1주, 부호가 포함된 숫자"""
    buy_trde_ori_nm_2: str
    """매수거래원명2"""
    buy_trde_ori_2: str
    """매수거래원2"""
    buy_trde_qty_2: str
    """매수거래량2 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_nm_3: str
    """매도거래원명3"""
    sel_trde_ori_3: str
    """매도거래원3"""
    sel_trde_qty_3: str
    """매도거래량3 — 단위: 1주, 부호가 포함된 숫자"""
    buy_trde_ori_nm_3: str
    """매수거래원명3"""
    buy_trde_ori_3: str
    """매수거래원3"""
    buy_trde_qty_3: str
    """매수거래량3 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_nm_4: str
    """매도거래원명4"""
    sel_trde_ori_4: str
    """매도거래원4"""
    sel_trde_qty_4: str
    """매도거래량4 — 단위: 1주, 부호가 포함된 숫자"""
    buy_trde_ori_nm_4: str
    """매수거래원명4"""
    buy_trde_ori_4: str
    """매수거래원4"""
    buy_trde_qty_4: str
    """매수거래량4 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_nm_5: str
    """매도거래원명5"""
    sel_trde_ori_5: str
    """매도거래원5"""
    sel_trde_qty_5: str
    """매도거래량5 — 단위: 1주, 부호가 포함된 숫자"""
    buy_trde_ori_nm_5: str
    """매수거래원명5"""
    buy_trde_ori_5: str
    """매수거래원5"""
    buy_trde_qty_5: str
    """매수거래량5 — 단위: 1주, 부호가 포함된 숫자"""


class TodayVsYesterdayExecutionItem(TypedDict, total=False):
    """ka10084 당일전일체결요청 — ``tdy_pred_cntr`` 목록의 한 줄."""

    tm: str
    """시간 — HHmmss"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    pre_rt: str
    """대비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    pri_sel_bid_unit: str
    """우선매도호가단위 — 단위: 원, 부호가 포함된 숫자"""
    pri_buy_bid_unit: str
    """우선매수호가단위 — 단위: 원, 부호가 포함된 숫자"""
    cntr_trde_qty: str
    """체결거래량 — 단위: 1주, 부호가 포함된 숫자"""
    sign: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    acc_trde_prica: str
    """누적거래대금 — 단위: 백만원"""
    cntr_str: str
    """체결강도 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    stex_tp: str
    """거래소구분 — KRX , NXT , 통합"""


class TodayVsYesterdayExecutionResponse(KiwoomResponse, total=False):
    """ka10084 당일전일체결요청 — ``api.stock_info.today_vs_yesterday_execution()`` 응답."""

    tdy_pred_cntr: list[TodayVsYesterdayExecutionItem]
    """당일전일체결"""


class TodayVsYesterdayVolumeItem(TypedDict, total=False):
    """ka10055 당일전일체결량요청 — ``tdy_pred_cntr_qty`` 목록의 한 줄."""

    cntr_tm: str
    """체결시간 — HHmmss"""
    cntr_pric: str
    """체결가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    cntr_qty: str
    """체결량 — 단위: 1주"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    acc_trde_prica: str
    """누적거래대금 — 단위: 백만원"""


class TodayVsYesterdayVolumeResponse(KiwoomResponse, total=False):
    """ka10055 당일전일체결량요청 — ``api.stock_info.today_vs_yesterday_volume()`` 응답."""

    tdy_pred_cntr_qty: list[TodayVsYesterdayVolumeItem]
    """당일전일체결량"""


class TradingAgentInstantVolumeItem(TypedDict, total=False):
    """ka10052 거래원순간거래량요청 — ``trde_ori_mont_trde_qty`` 목록의 한 줄."""

    tm: str
    """시간 — HHmmss"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    trde_ori_nm: str
    """거래원명"""
    tp: str
    """구분"""
    mont_trde_qty: str
    """순간거래량 — 단위: 1주"""
    acc_netprps: str
    """누적순매수 — 단위: 1주"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class TradingAgentInstantVolumeResponse(KiwoomResponse, total=False):
    """ka10052 거래원순간거래량요청 — ``api.stock_info.trading_agent_instant_volume()`` 응답."""

    trde_ori_mont_trde_qty: list[TradingAgentInstantVolumeItem]
    """거래원순간거래량"""


class TradingAgentSupplyDemandItem(TypedDict, total=False):
    """ka10043 거래원매물대분석요청 — ``trde_ori_prps_anly`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    close_pric: str
    """종가 — 단위: 원"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    sel_qty: str
    """매도량 — 단위: 1주"""
    buy_qty: str
    """매수량 — 단위: 1주"""
    netprps_qty: str
    """순매수수량 — 단위: 1주"""
    trde_qty_sum: str
    """거래량합 — 단위: 1주"""
    trde_wght: str
    """거래비중 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class TradingAgentSupplyDemandResponse(KiwoomResponse, total=False):
    """ka10043 거래원매물대분석요청 — ``api.stock_info.trading_agent_supply_demand()`` 응답."""

    trde_ori_prps_anly: list[TradingAgentSupplyDemandItem]
    """거래원매물대분석"""


class TradingVolumeUpdateItem(TypedDict, total=False):
    """ka10024 거래량갱신요청 — ``trde_qty_updt`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    prev_trde_qty: str
    """이전거래량 — 단위: 1주"""
    now_trde_qty: str
    """현재거래량 — 단위: 1주"""
    sel_bid: str
    """매도호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_bid: str
    """매수호가 — 단위: 원, 부호가 포함된 숫자"""


class TradingVolumeUpdateResponse(KiwoomResponse, total=False):
    """ka10024 거래량갱신요청 — ``api.stock_info.trading_volume_update()`` 응답."""

    trde_qty_updt: list[TradingVolumeUpdateItem]
    """거래량갱신"""


class UpperLowerLimitItem(TypedDict, total=False):
    """ka10017 상하한가요청 — ``updown_pric`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_infr: str
    """종목정보"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    pred_trde_qty: str
    """전일거래량 — 단위: 1주"""
    sel_req: str
    """매도잔량 — 단위: 1주"""
    sel_bid: str
    """매도호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_bid: str
    """매수호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_req: str
    """매수잔량 — 단위: 1주"""
    cnt: str
    """횟수"""


class UpperLowerLimitResponse(KiwoomResponse, total=False):
    """ka10017 상하한가요청 — ``api.stock_info.upper_lower_limit()`` 응답."""

    updown_pric: list[UpperLowerLimitItem]
    """상하한가"""


class ViTriggeredStocksItem(TypedDict, total=False):
    """ka10054 변동성완화장치발동종목요청 — ``motn_stk`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    motn_pric: str
    """발동가격 — 단위: 원"""
    dynm_dispty_rt: str
    """동적괴리율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_cntr_proc_time: str
    """매매체결처리시각 — HHmmss"""
    virelis_time: str
    """VI해제시각 — HHmmss"""
    viaplc_tp: str
    """VI적용구분"""
    dynm_stdpc: str
    """동적기준가격 — 단위: 원"""
    static_stdpc: str
    """정적기준가격 — 단위: 원"""
    static_dispty_rt: str
    """정적괴리율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    open_pric_pre_flu_rt: str
    """시가대비등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    vimotn_cnt: str
    """VI발동횟수"""
    stex_tp: str
    """거래소구분"""


class ViTriggeredStocksResponse(KiwoomResponse, total=False):
    """ka10054 변동성완화장치발동종목요청 — ``api.stock_info.vi_triggered_stocks()`` 응답."""

    motn_stk: list[ViTriggeredStocksItem]
    """발동종목"""


class VolumeConcentrationItem(TypedDict, total=False):
    """ka10025 매물대집중요청 — ``prps_cnctr`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    now_trde_qty: str
    """현재거래량 — 단위: 1주"""
    pric_strt: str
    """가격대시작 — 단위: 원"""
    pric_end: str
    """가격대끝 — 단위: 원"""
    prps_qty: str
    """매물량 — 단위: 1주"""
    prps_rt: str
    """매물비 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class VolumeConcentrationResponse(KiwoomResponse, total=False):
    """ka10025 매물대집중요청 — ``api.stock_info.volume_concentration()`` 응답."""

    prps_cnctr: list[VolumeConcentrationItem]
    """매물대집중"""


class WatchlistStockInfoItem(TypedDict, total=False):
    """ka10095 지정종목 정보요청 — ``atn_stk_infr`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    base_pric: str
    """기준가 — 단위: 원"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    trde_prica: str
    """거래대금 — 단위: 백만원"""
    cntr_qty: str
    """체결량 — 단위: 1주, 부호가 포함된 숫자"""
    cntr_str: str
    """체결강도 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    pred_trde_qty_pre: str
    """전일거래량대비"""
    sel_bid: str
    """매도호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_bid: str
    """매수호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_1th_bid: str
    """매도1차호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_2th_bid: str
    """매도2차호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_3th_bid: str
    """매도3차호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_4th_bid: str
    """매도4차호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_5th_bid: str
    """매도5차호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_1th_bid: str
    """매수1차호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_2th_bid: str
    """매수2차호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_3th_bid: str
    """매수3차호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_4th_bid: str
    """매수4차호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_5th_bid: str
    """매수5차호가 — 단위: 원, 부호가 포함된 숫자"""
    upl_pric: str
    """상한가 — 단위: 원, 부호가 포함된 숫자"""
    lst_pric: str
    """하한가 — 단위: 원, 부호가 포함된 숫자"""
    open_pric: str
    """시가 — 단위: 원, 부호가 포함된 숫자"""
    high_pric: str
    """고가 — 단위: 원, 부호가 포함된 숫자"""
    low_pric: str
    """저가 — 단위: 원, 부호가 포함된 숫자"""
    close_pric: str
    """종가 — 단위: 원, 부호가 포함된 숫자"""
    cntr_tm: str
    """체결시간 — HHmmss"""
    exp_cntr_pric: str
    """예상체결가 — 단위: 원, 부호가 포함된 숫자"""
    exp_cntr_qty: str
    """예상체결량 — 단위: 1주"""
    cap: str
    """자본금 — 단위: 억원"""
    fav: str
    """액면가 — 단위: 원"""
    mac: str
    """시가총액 — 단위: 억원"""
    stkcnt: str
    """주식수 — 단위: 1주"""
    bid_tm: str
    """호가시간 — HHmmss"""
    dt: str
    """일자 — YYYYMMDD"""
    pri_sel_req: str
    """우선매도잔량 — 단위: 1주"""
    pri_buy_req: str
    """우선매수잔량 — 단위: 1주"""
    pri_sel_cnt: str
    """우선매도건수"""
    pri_buy_cnt: str
    """우선매수건수"""
    tot_sel_req: str
    """총매도잔량 — 단위: 1주"""
    tot_buy_req: str
    """총매수잔량 — 단위: 1주"""
    tot_sel_cnt: str
    """총매도건수"""
    tot_buy_cnt: str
    """총매수건수"""
    prty: str
    """패리티 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    gear: str
    """기어링 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    pl_qutr: str
    """손익분기 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    cap_support: str
    """자본지지 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    elwexec_pric: str
    """ELW행사가 — 단위: 원"""
    cnvt_rt: str
    """전환비율 — 단위: %, 부호 포함 소수점 넷째 자리까지 포맷된 백분율"""
    elwexpr_dt: str
    """ELW만기일 — YYYYMMDD"""
    cntr_engg: str
    """미결제약정"""
    cntr_pred_pre: str
    """미결제전일대비"""
    theory_pric: str
    """이론가"""
    innr_vltl: str
    """내재변동성"""
    delta: str
    """델타"""
    gam: str
    """감마"""
    theta: str
    """쎄타"""
    vega: str
    """베가"""
    law: str
    """로"""


class WatchlistStockInfoResponse(KiwoomResponse, total=False):
    """ka10095 지정종목 정보요청 — ``api.stock_info.watchlist_stock_info()`` 응답."""

    atn_stk_infr: list[WatchlistStockInfoItem]
    """관심종목정보"""


class AfterHoursInvestorTradingItem(TypedDict, total=False):
    """ka10066 장마감후투자자별매매요청 — ``opaf_invsr_trde`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    ind_invsr: str
    """개인투자자 — 단위: 백만원, 1주"""
    frgnr_invsr: str
    """외국인투자자 — 단위: 백만원, 1주"""
    orgn: str
    """기관계 — 단위: 백만원, 1주"""
    fnnc_invt: str
    """금융투자 — 단위: 백만원, 1주"""
    insrnc: str
    """보험 — 단위: 백만원, 1주"""
    invtrt: str
    """투신 — 단위: 백만원, 1주"""
    etc_fnnc: str
    """기타금융 — 단위: 백만원, 1주"""
    bank: str
    """은행 — 단위: 백만원, 1주"""
    penfnd_etc: str
    """연기금등 — 단위: 백만원, 1주"""
    samo_fund: str
    """사모펀드 — 단위: 백만원, 1주"""
    natn: str
    """국가 — 단위: 백만원, 1주"""
    etc_corp: str
    """기타법인 — 단위: 백만원, 1주"""


class AfterHoursInvestorTradingResponse(KiwoomResponse, total=False):
    """ka10066 장마감후투자자별매매요청 — ``api.market.after_hours_investor_trading()`` 응답."""

    opaf_invsr_trde: list[AfterHoursInvestorTradingItem]
    """장중투자자별매매차트"""


class AfterHoursSinglePriceResponse(KiwoomResponse, total=False):
    """ka10087 시간외단일가요청 — ``api.market.after_hours_single_price()`` 응답."""

    bid_req_base_tm: str
    """호가잔량기준시간 — HHmmss"""
    ovt_sigpric_sel_bid_jub_pre_5: str
    """시간외단일가_매도호가직전대비5 — 단위: 1주, 부호가 포함된 숫자"""
    ovt_sigpric_sel_bid_jub_pre_4: str
    """시간외단일가_매도호가직전대비4 — 단위: 1주, 부호가 포함된 숫자"""
    ovt_sigpric_sel_bid_jub_pre_3: str
    """시간외단일가_매도호가직전대비3 — 단위: 1주, 부호가 포함된 숫자"""
    ovt_sigpric_sel_bid_jub_pre_2: str
    """시간외단일가_매도호가직전대비2 — 단위: 1주, 부호가 포함된 숫자"""
    ovt_sigpric_sel_bid_jub_pre_1: str
    """시간외단일가_매도호가직전대비1 — 단위: 1주, 부호가 포함된 숫자"""
    ovt_sigpric_sel_bid_qty_5: str
    """시간외단일가_매도호가수량5 — 단위: 1주"""
    ovt_sigpric_sel_bid_qty_4: str
    """시간외단일가_매도호가수량4 — 단위: 1주"""
    ovt_sigpric_sel_bid_qty_3: str
    """시간외단일가_매도호가수량3 — 단위: 1주"""
    ovt_sigpric_sel_bid_qty_2: str
    """시간외단일가_매도호가수량2 — 단위: 1주"""
    ovt_sigpric_sel_bid_qty_1: str
    """시간외단일가_매도호가수량1 — 단위: 1주"""
    ovt_sigpric_sel_bid_5: str
    """시간외단일가_매도호가5 — 단위: 원, 부호가 포함된 숫자"""
    ovt_sigpric_sel_bid_4: str
    """시간외단일가_매도호가4 — 단위: 원, 부호가 포함된 숫자"""
    ovt_sigpric_sel_bid_3: str
    """시간외단일가_매도호가3 — 단위: 원, 부호가 포함된 숫자"""
    ovt_sigpric_sel_bid_2: str
    """시간외단일가_매도호가2 — 단위: 원, 부호가 포함된 숫자"""
    ovt_sigpric_sel_bid_1: str
    """시간외단일가_매도호가1 — 단위: 원, 부호가 포함된 숫자"""
    ovt_sigpric_buy_bid_1: str
    """시간외단일가_매수호가1 — 단위: 원, 부호가 포함된 숫자"""
    ovt_sigpric_buy_bid_2: str
    """시간외단일가_매수호가2 — 단위: 원, 부호가 포함된 숫자"""
    ovt_sigpric_buy_bid_3: str
    """시간외단일가_매수호가3 — 단위: 원, 부호가 포함된 숫자"""
    ovt_sigpric_buy_bid_4: str
    """시간외단일가_매수호가4 — 단위: 원, 부호가 포함된 숫자"""
    ovt_sigpric_buy_bid_5: str
    """시간외단일가_매수호가5 — 단위: 원, 부호가 포함된 숫자"""
    ovt_sigpric_buy_bid_qty_1: str
    """시간외단일가_매수호가수량1 — 단위: 1주"""
    ovt_sigpric_buy_bid_qty_2: str
    """시간외단일가_매수호가수량2 — 단위: 1주"""
    ovt_sigpric_buy_bid_qty_3: str
    """시간외단일가_매수호가수량3 — 단위: 1주"""
    ovt_sigpric_buy_bid_qty_4: str
    """시간외단일가_매수호가수량4 — 단위: 1주"""
    ovt_sigpric_buy_bid_qty_5: str
    """시간외단일가_매수호가수량5 — 단위: 1주"""
    ovt_sigpric_buy_bid_jub_pre_1: str
    """시간외단일가_매수호가직전대비1 — 단위: 1주, 부호가 포함된 숫자"""
    ovt_sigpric_buy_bid_jub_pre_2: str
    """시간외단일가_매수호가직전대비2 — 단위: 1주, 부호가 포함된 숫자"""
    ovt_sigpric_buy_bid_jub_pre_3: str
    """시간외단일가_매수호가직전대비3 — 단위: 1주, 부호가 포함된 숫자"""
    ovt_sigpric_buy_bid_jub_pre_4: str
    """시간외단일가_매수호가직전대비4 — 단위: 1주, 부호가 포함된 숫자"""
    ovt_sigpric_buy_bid_jub_pre_5: str
    """시간외단일가_매수호가직전대비5 — 단위: 1주, 부호가 포함된 숫자"""
    ovt_sigpric_sel_bid_tot_req: str
    """시간외단일가_매도호가총잔량 — 단위: 1주"""
    ovt_sigpric_buy_bid_tot_req: str
    """시간외단일가_매수호가총잔량 — 단위: 1주"""
    sel_bid_tot_req_jub_pre: str
    """매도호가총잔량직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_bid_tot_req: str
    """매도호가총잔량 — 단위: 1주"""
    buy_bid_tot_req: str
    """매수호가총잔량 — 단위: 1주"""
    buy_bid_tot_req_jub_pre: str
    """매수호가총잔량직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    ovt_sel_bid_tot_req_jub_pre: str
    """시간외매도호가총잔량직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    ovt_sel_bid_tot_req: str
    """시간외매도호가총잔량 — 단위: 1주"""
    ovt_buy_bid_tot_req: str
    """시간외매수호가총잔량 — 단위: 1주"""
    ovt_buy_bid_tot_req_jub_pre: str
    """시간외매수호가총잔량직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    ovt_sigpric_cur_prc: str
    """시간외단일가_현재가 — 단위: 원, 부호가 포함된 숫자"""
    ovt_sigpric_pred_pre_sig: str
    """시간외단일가_전일대비기호"""
    ovt_sigpric_pred_pre: str
    """시간외단일가_전일대비 — 단위: 원, 부호가 포함된 숫자"""
    ovt_sigpric_flu_rt: str
    """시간외단일가_등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    ovt_sigpric_acc_trde_qty: str
    """시간외단일가_누적거래량 — 단위: 1주"""


class BrokerStockTradingTrendItem(TypedDict, total=False):
    """ka10078 증권사별종목매매동향요청 — ``sec_stk_trde_trend`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    netprps_qty: str
    """순매수수량 — 단위: 1주"""
    buy_qty: str
    """매수수량 — 단위: 1주"""
    sell_qty: str
    """매도수량 — 단위: 1주"""


class BrokerStockTradingTrendResponse(KiwoomResponse, total=False):
    """ka10078 증권사별종목매매동향요청 — ``api.market.broker_stock_trading_trend()`` 응답."""

    sec_stk_trde_trend: list[BrokerStockTradingTrendItem]
    """증권사별종목매매동향"""


class CumulativeProgramTradingItem(TypedDict, total=False):
    """ka90007 프로그램매매누적추이요청 — ``prm_trde_acc_trnsn`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    kospi200: str
    """KOSPI200 — 부호가 포함된 숫자"""
    basis: str
    """BASIS — 소수점 둘째 자리까지 포맷된 숫자"""
    dfrt_trde_tdy: str
    """차익거래당일 — 단위: 백만원 혹은 1000주, 부호가 포함된 숫자"""
    dfrt_trde_acc: str
    """차익거래누적 — 단위: 백만원 혹은 1000주, 부호가 포함된 숫자"""
    ndiffpro_trde_tdy: str
    """비차익거래당일 — 단위: 백만원 혹은 1000주, 부호가 포함된 숫자"""
    ndiffpro_trde_acc: str
    """비차익거래누적 — 단위: 백만원 혹은 1000주, 부호가 포함된 숫자"""
    all_tdy: str
    """전체당일 — 단위: 백만원 혹은 1000주, 부호가 포함된 숫자"""
    all_acc: str
    """전체누적 — 단위: 백만원 혹은 1000주, 부호가 포함된 숫자"""


class CumulativeProgramTradingResponse(KiwoomResponse, total=False):
    """ka90007 프로그램매매누적추이요청 — ``api.market.cumulative_program_trading()`` 응답."""

    prm_trde_acc_trnsn: list[CumulativeProgramTradingItem]
    """프로그램매매누적추이"""


class DailyExecutionStrengthItem(TypedDict, total=False):
    """ka10047 체결강도추이일별요청 — ``cntr_str_daly`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    acc_trde_prica: str
    """누적거래대금 — 단위: 백만원"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    cntr_str: str
    """체결강도 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    cntr_str_5min: str
    """체결강도5일 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    cntr_str_20min: str
    """체결강도20일 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    cntr_str_60min: str
    """체결강도60일 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""


class DailyExecutionStrengthResponse(KiwoomResponse, total=False):
    """ka10047 체결강도추이일별요청 — ``api.market.daily_execution_strength()`` 응답."""

    cntr_str_daly: list[DailyExecutionStrengthItem]
    """체결강도일별"""


class DailyInstitutionalTradingItem(TypedDict, total=False):
    """ka10044 일별기관매매종목요청 — ``daly_orgn_trde_stk`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    netprps_qty: str
    """순매수수량 — 단위: 100주"""
    netprps_amt: str
    """순매수금액 — 단위: 백만원"""


class DailyInstitutionalTradingResponse(KiwoomResponse, total=False):
    """ka10044 일별기관매매종목요청 — ``api.market.daily_institutional_trading()`` 응답."""

    daly_orgn_trde_stk: list[DailyInstitutionalTradingItem]
    """일별기관매매종목"""


class DailyStockPriceItem(TypedDict, total=False):
    """ka10086 일별주가요청 — ``daly_stkpc`` 목록의 한 줄."""

    date: str
    """날짜 — YYYYMMDD"""
    open_pric: str
    """시가 — 단위: 원, 부호가 포함된 숫자"""
    high_pric: str
    """고가 — 단위: 원, 부호가 포함된 숫자"""
    low_pric: str
    """저가 — 단위: 원, 부호가 포함된 숫자"""
    close_pric: str
    """종가 — 단위: 원, 부호가 포함된 숫자"""
    pred_rt: str
    """전일비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    amt_mn: str
    """금액(백만) — 단위: 백만원"""
    crd_rt: str
    """신용비 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    ind: str
    """개인 — 단위: 백만원, 1주, 부호가 포함된 숫자"""
    orgn: str
    """기관 — 단위: 백만원, 1주, 부호가 포함된 숫자"""
    for_qty: str
    """외인수량 — 단위: 백만원, 1주, 부호가 포함된 숫자"""
    frgn: str
    """외국계 — 단위: 백만원, 1주, 부호가 포함된 숫자"""
    prm: str
    """프로그램 — 단위: 백만원, 1주, 부호가 포함된 숫자"""
    for_rt: str
    """외인비 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    for_poss: str
    """외인보유 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    for_wght: str
    """외인비중 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    for_netprps: str
    """외인순매수 — 단위: 백만원, 1주, 부호가 포함된 숫자"""
    orgn_netprps: str
    """기관순매수 — 단위: 백만원, 1주, 부호가 포함된 숫자"""
    ind_netprps: str
    """개인순매수 — 단위: 백만원, 1주, 부호가 포함된 숫자"""
    crd_remn_rt: str
    """신용잔고율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class DailyStockPriceResponse(KiwoomResponse, total=False):
    """ka10086 일별주가요청 — ``api.market.daily_stock_price()`` 응답."""

    daly_stkpc: list[DailyStockPriceItem]
    """일별주가"""


class GoldSpotDailyTrendItem(TypedDict, total=False):
    """ka50012 금현물일별추이 — ``gold_daly_trnsn`` 목록의 한 줄."""

    cur_prc: str
    """종가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre: str
    """전일 대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """누적 거래량 — 단위: 1000주"""
    acc_trde_prica: str
    """누적 거래대금(백만) — 단위: 백만원"""
    open_pric: str
    """시가 — 단위: 원, 부호가 포함된 숫자"""
    high_pric: str
    """고가 — 단위: 원, 부호가 포함된 숫자"""
    low_pric: str
    """저가 — 단위: 원, 부호가 포함된 숫자"""
    dt: str
    """일자 — YYYYMMDD"""
    pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    orgn_netprps: str
    """기관 순매수 수량 — 단위: 1000주"""
    for_netprps: str
    """외국인 순매수 수량 — 단위: 1000주"""
    ind_netprps: str
    """순매매량(개인) — 단위: 1000주"""


class GoldSpotDailyTrendResponse(KiwoomResponse, total=False):
    """ka50012 금현물일별추이 — ``api.market.gold_spot_daily_trend()`` 응답."""

    gold_daly_trnsn: list[GoldSpotDailyTrendItem]
    """금현물일별추이"""


class GoldSpotExecutionTrendItem(TypedDict, total=False):
    """ka50010 금현물체결추이 — ``gold_cntr`` 목록의 한 줄."""

    cntr_pric: str
    """체결가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre: str
    """전일 대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """누적 거래량 — 단위: 1주"""
    acc_trde_prica: str
    """누적 거래대금 — 단위: 원"""
    cntr_trde_qty: str
    """거래량(체결량) — 단위: 1주"""
    tm: str
    """체결시간 — HHmmss"""
    pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pri_sel_bid_unit: str
    """매도호가 — 단위: 원, 부호가 포함된 숫자"""
    pri_buy_bid_unit: str
    """매수호가 — 단위: 원, 부호가 포함된 숫자"""
    trde_pre: str
    """전일 거래량 대비 비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_tern_rt: str
    """전일 거래량 대비 순간 거래량 비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    cntr_str: str
    """체결강도 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""


class GoldSpotExecutionTrendResponse(KiwoomResponse, total=False):
    """ka50010 금현물체결추이 — ``api.market.gold_spot_execution_trend()`` 응답."""

    gold_cntr: list[GoldSpotExecutionTrendItem]
    """금현물체결추이"""


class GoldSpotExpectedExecutionItem(TypedDict, total=False):
    """ka50087 금현물예상체결 — ``gold_expt_exec`` 목록의 한 줄."""

    exp_cntr_pric: str
    """예상 체결가 — 단위: 원, 부호가 포함된 숫자"""
    exp_pred_pre: str
    """예상 체결가 전일대비 — 단위: 원, 부호가 포함된 숫자"""
    exp_flu_rt: str
    """예상 체결가 등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    exp_acc_trde_qty: str
    """예상 체결 수량(누적)"""
    exp_cntr_trde_qty: str
    """예상 체결 수량"""
    exp_tm: str
    """예상 체결 시간 — HHmmss"""
    exp_pre_sig: str
    """예상 체결가 전일대비기호"""
    stex_tp: str
    """거래소 구분"""


class GoldSpotExpectedExecutionResponse(KiwoomResponse, total=False):
    """ka50087 금현물예상체결 — ``api.market.gold_spot_expected_execution()`` 응답."""

    gold_expt_exec: list[GoldSpotExpectedExecutionItem]
    """금현물예상체결"""


class GoldSpotOrderBookItem(TypedDict, total=False):
    """ka50101 금현물 호가 — ``gold_bid`` 목록의 한 줄."""

    cntr_pric: str
    """체결가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre: str
    """전일 대비(원) — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """누적 거래량 — 단위: 1주"""
    acc_trde_prica: str
    """누적 거래대금 — 단위: 백만원"""
    cntr_trde_qty: str
    """거래량(체결량) — 단위: 1주"""
    tm: str
    """체결시간 — HHmmss"""
    pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pri_sel_bid_unit: str
    """매도호가 — 단위: 원, 부호가 포함된 숫자"""
    pri_buy_bid_unit: str
    """매수호가 — 단위: 원, 부호가 포함된 숫자"""
    trde_pre: str
    """전일 거래량 대비 비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_tern_rt: str
    """전일 거래량 대비 순간 거래량 비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    cntr_str: str
    """체결강도 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    lpmmcm_nm_1: str
    """K.O 접근도"""
    stex_tp: str
    """거래소구분"""


class GoldSpotOrderBookResponse(KiwoomResponse, total=False):
    """ka50101 금현물 호가 — ``api.market.gold_spot_order_book()`` 응답."""

    gold_bid: list[GoldSpotOrderBookItem]
    """금현물호가"""


class GoldSpotPriceInfoResponse(KiwoomResponse, total=False):
    """ka50100 금현물 시세정보 — ``api.market.gold_spot_price_info()`` 응답."""

    pred_pre_sig: str
    """전일대비기호"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    open_pric: str
    """시가 — 단위: 원, 부호가 포함된 숫자"""
    high_pric: str
    """고가 — 단위: 원, 부호가 포함된 숫자"""
    low_pric: str
    """저가 — 단위: 원, 부호가 포함된 숫자"""
    pred_rt: str
    """전일비 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    upl_pric: str
    """상한가 — 단위: 원, 부호가 포함된 숫자"""
    lst_pric: str
    """하한가 — 단위: 원, 부호가 포함된 숫자"""
    pred_close_pric: str
    """전일종가 — 단위: 원"""


class HourlyExecutionStrengthItem(TypedDict, total=False):
    """ka10046 체결강도추이시간별요청 — ``cntr_str_tm`` 목록의 한 줄."""

    cntr_tm: str
    """체결시간 — HHmmss"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    acc_trde_prica: str
    """누적거래대금 — 단위: 백만원"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    cntr_str: str
    """체결강도 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    cntr_str_5min: str
    """체결강도5분 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    cntr_str_20min: str
    """체결강도20분 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    cntr_str_60min: str
    """체결강도60분 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    stex_tp: str
    """거래소구분"""


class HourlyExecutionStrengthResponse(KiwoomResponse, total=False):
    """ka10046 체결강도추이시간별요청 — ``api.market.hourly_execution_strength()`` 응답."""

    cntr_str_tm: list[HourlyExecutionStrengthItem]
    """체결강도시간별"""


class InstitutionalTradingTrendItem(TypedDict, total=False):
    """ka10045 종목별기관매매추이요청 — ``stk_orgn_trde_trnsn`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    close_pric: str
    """종가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    orgn_dt_acc: str
    """기관기간누적"""
    orgn_daly_nettrde_qty: str
    """기관일별순매매수량 — 단위: 1주"""
    for_dt_acc: str
    """외인기간누적"""
    for_daly_nettrde_qty: str
    """외인일별순매매수량 — 단위: 1주"""
    limit_exh_rt: str
    """한도소진율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class InstitutionalTradingTrendResponse(KiwoomResponse, total=False):
    """ka10045 종목별기관매매추이요청 — ``api.market.institutional_trading_trend()`` 응답."""

    orgn_prsm_avg_pric: str
    """기관추정평균가 — 단위: 원"""
    for_prsm_avg_pric: str
    """외인추정평균가 — 단위: 원"""
    stk_orgn_trde_trnsn: list[InstitutionalTradingTrendItem]
    """종목별기관매매추이"""


class IntradayInvestorTradingItem(TypedDict, total=False):
    """ka10063 장중투자자별매매요청 — ``opmr_invsr_trde`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    netprps_amt: str
    """순매수금액 — 단위: 백만원"""
    prev_netprps_amt: str
    """이전순매수금액 — 단위: 백만원"""
    buy_amt: str
    """매수금액 — 단위: 백만원"""
    netprps_amt_irds: str
    """순매수금액증감 — 단위: 백만원"""
    buy_amt_irds: str
    """매수금액증감 — 단위: 백만원"""
    sell_amt: str
    """매도금액 — 단위: 백만원"""
    sell_amt_irds: str
    """매도금액증감 — 단위: 백만원"""
    netprps_qty: str
    """순매수수량 — 단위: 1주"""
    prev_pot_netprps_qty: str
    """이전시점순매수수량 — 단위: 1주"""
    netprps_irds: str
    """순매수증감 — 단위: 1주"""
    buy_qty: str
    """매수수량 — 단위: 1주"""
    buy_qty_irds: str
    """매수수량증감 — 단위: 1주"""
    sell_qty: str
    """매도수량 — 단위: 1주"""
    sell_qty_irds: str
    """매도수량증감 — 단위: 1주"""


class IntradayInvestorTradingResponse(KiwoomResponse, total=False):
    """ka10063 장중투자자별매매요청 — ``api.market.intraday_investor_trading()`` 응답."""

    opmr_invsr_trde: list[IntradayInvestorTradingItem]
    """장중투자자별매매"""


class OrderBookInfoResponse(KiwoomResponse, total=False):
    """ka10007 시세표성정보요청 — ``api.market.order_book_info()`` 응답."""

    stk_nm: str
    """종목명"""
    stk_cd: str
    """종목코드"""
    date: str
    """날짜 — YYYYMMDD"""
    tm: str
    """시간 — HHmmss"""
    pred_close_pric: str
    """전일종가 — 단위: 원"""
    pred_trde_qty: str
    """전일거래량 — 단위: 1주"""
    upl_pric: str
    """상한가 — 단위: 원, 부호가 포함된 숫자"""
    lst_pric: str
    """하한가 — 단위: 원, 부호가 포함된 숫자"""
    pred_trde_prica: str
    """전일거래대금 — 단위: 백만원"""
    flo_stkcnt: str
    """상장주식수 — 단위: 1주"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    smbol: str
    """부호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    pred_rt: str
    """전일비 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    open_pric: str
    """시가 — 단위: 원, 부호가 포함된 숫자"""
    high_pric: str
    """고가 — 단위: 원, 부호가 포함된 숫자"""
    low_pric: str
    """저가 — 단위: 원, 부호가 포함된 숫자"""
    cntr_qty: str
    """체결량 — 단위: 1주"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    trde_prica: str
    """거래대금 — 단위: 백만원"""
    exp_cntr_pric: str
    """예상체결가 — 단위: 원, 부호가 포함된 숫자"""
    exp_cntr_qty: str
    """예상체결량 — 단위: 1주"""
    exp_sel_pri_bid: str
    """예상매도우선호가 — 단위: 원, 부호가 포함된 숫자"""
    exp_buy_pri_bid: str
    """예상매수우선호가 — 단위: 원, 부호가 포함된 숫자"""
    trde_strt_dt: str
    """거래시작일 — YYYYMMDD"""
    exec_pric: str
    """행사가격 — 단위: 원"""
    hgst_pric: str
    """최고가 — 단위: 원, 부호가 포함된 숫자"""
    lwst_pric: str
    """최저가 — 단위: 원, 부호가 포함된 숫자"""
    hgst_pric_dt: str
    """최고가일 — YYYYMMDD"""
    lwst_pric_dt: str
    """최저가일 — YYYYMMDD"""
    sel_1bid: str
    """매도1호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_2bid: str
    """매도2호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_3bid: str
    """매도3호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_4bid: str
    """매도4호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_5bid: str
    """매도5호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_6bid: str
    """매도6호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_7bid: str
    """매도7호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_8bid: str
    """매도8호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_9bid: str
    """매도9호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_10bid: str
    """매도10호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_1bid: str
    """매수1호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_2bid: str
    """매수2호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_3bid: str
    """매수3호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_4bid: str
    """매수4호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_5bid: str
    """매수5호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_6bid: str
    """매수6호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_7bid: str
    """매수7호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_8bid: str
    """매수8호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_9bid: str
    """매수9호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_10bid: str
    """매수10호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_1bid_req: str
    """매도1호가잔량 — 단위: 1주"""
    sel_2bid_req: str
    """매도2호가잔량 — 단위: 1주"""
    sel_3bid_req: str
    """매도3호가잔량 — 단위: 1주"""
    sel_4bid_req: str
    """매도4호가잔량 — 단위: 1주"""
    sel_5bid_req: str
    """매도5호가잔량 — 단위: 1주"""
    sel_6bid_req: str
    """매도6호가잔량 — 단위: 1주"""
    sel_7bid_req: str
    """매도7호가잔량 — 단위: 1주"""
    sel_8bid_req: str
    """매도8호가잔량 — 단위: 1주"""
    sel_9bid_req: str
    """매도9호가잔량 — 단위: 1주"""
    sel_10bid_req: str
    """매도10호가잔량 — 단위: 1주"""
    buy_1bid_req: str
    """매수1호가잔량 — 단위: 1주"""
    buy_2bid_req: str
    """매수2호가잔량 — 단위: 1주"""
    buy_3bid_req: str
    """매수3호가잔량 — 단위: 1주"""
    buy_4bid_req: str
    """매수4호가잔량 — 단위: 1주"""
    buy_5bid_req: str
    """매수5호가잔량 — 단위: 1주"""
    buy_6bid_req: str
    """매수6호가잔량 — 단위: 1주"""
    buy_7bid_req: str
    """매수7호가잔량 — 단위: 1주"""
    buy_8bid_req: str
    """매수8호가잔량 — 단위: 1주"""
    buy_9bid_req: str
    """매수9호가잔량 — 단위: 1주"""
    buy_10bid_req: str
    """매수10호가잔량 — 단위: 1주"""
    sel_1bid_jub_pre: str
    """매도1호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_2bid_jub_pre: str
    """매도2호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_3bid_jub_pre: str
    """매도3호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_4bid_jub_pre: str
    """매도4호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_5bid_jub_pre: str
    """매도5호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_6bid_jub_pre: str
    """매도6호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_7bid_jub_pre: str
    """매도7호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_8bid_jub_pre: str
    """매도8호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_9bid_jub_pre: str
    """매도9호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_10bid_jub_pre: str
    """매도10호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_1bid_jub_pre: str
    """매수1호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_2bid_jub_pre: str
    """매수2호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_3bid_jub_pre: str
    """매수3호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_4bid_jub_pre: str
    """매수4호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_5bid_jub_pre: str
    """매수5호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_6bid_jub_pre: str
    """매수6호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_7bid_jub_pre: str
    """매수7호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_8bid_jub_pre: str
    """매수8호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_9bid_jub_pre: str
    """매수9호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_10bid_jub_pre: str
    """매수10호가직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_1bid_cnt: str
    """매도1호가건수"""
    sel_2bid_cnt: str
    """매도2호가건수"""
    sel_3bid_cnt: str
    """매도3호가건수"""
    sel_4bid_cnt: str
    """매도4호가건수"""
    sel_5bid_cnt: str
    """매도5호가건수"""
    buy_1bid_cnt: str
    """매수1호가건수"""
    buy_2bid_cnt: str
    """매수2호가건수"""
    buy_3bid_cnt: str
    """매수3호가건수"""
    buy_4bid_cnt: str
    """매수4호가건수"""
    buy_5bid_cnt: str
    """매수5호가건수"""
    lpsel_1bid_req: str
    """LP매도1호가잔량 — 단위: 1주"""
    lpsel_2bid_req: str
    """LP매도2호가잔량 — 단위: 1주"""
    lpsel_3bid_req: str
    """LP매도3호가잔량 — 단위: 1주"""
    lpsel_4bid_req: str
    """LP매도4호가잔량 — 단위: 1주"""
    lpsel_5bid_req: str
    """LP매도5호가잔량 — 단위: 1주"""
    lpsel_6bid_req: str
    """LP매도6호가잔량 — 단위: 1주"""
    lpsel_7bid_req: str
    """LP매도7호가잔량 — 단위: 1주"""
    lpsel_8bid_req: str
    """LP매도8호가잔량 — 단위: 1주"""
    lpsel_9bid_req: str
    """LP매도9호가잔량 — 단위: 1주"""
    lpsel_10bid_req: str
    """LP매도10호가잔량 — 단위: 1주"""
    lpbuy_1bid_req: str
    """LP매수1호가잔량 — 단위: 1주"""
    lpbuy_2bid_req: str
    """LP매수2호가잔량 — 단위: 1주"""
    lpbuy_3bid_req: str
    """LP매수3호가잔량 — 단위: 1주"""
    lpbuy_4bid_req: str
    """LP매수4호가잔량 — 단위: 1주"""
    lpbuy_5bid_req: str
    """LP매수5호가잔량 — 단위: 1주"""
    lpbuy_6bid_req: str
    """LP매수6호가잔량 — 단위: 1주"""
    lpbuy_7bid_req: str
    """LP매수7호가잔량 — 단위: 1주"""
    lpbuy_8bid_req: str
    """LP매수8호가잔량 — 단위: 1주"""
    lpbuy_9bid_req: str
    """LP매수9호가잔량 — 단위: 1주"""
    lpbuy_10bid_req: str
    """LP매수10호가잔량 — 단위: 1주"""
    tot_buy_req: str
    """총매수잔량 — 단위: 1주"""
    tot_sel_req: str
    """총매도잔량 — 단위: 1주"""
    tot_buy_cnt: str
    """총매수건수"""
    tot_sel_cnt: str
    """총매도건수"""


class ProgramArbitrageBalanceItem(TypedDict, total=False):
    """ka90006 프로그램매매차익잔고추이요청 — ``prm_trde_dfrt_remn_trnsn`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    buy_dfrt_trde_qty: str
    """매수차익거래수량 — 단위: 1000주"""
    buy_dfrt_trde_amt: str
    """매수차익거래금액 — 단위: 백만원"""
    buy_dfrt_trde_irds_amt: str
    """매수차익거래증감액 — 단위: 백만원, 부호가 포함된 숫자"""
    sel_dfrt_trde_qty: str
    """매도차익거래수량 — 단위: 1000주"""
    sel_dfrt_trde_amt: str
    """매도차익거래금액 — 단위: 백만원"""
    sel_dfrt_trde_irds_amt: str
    """매도차익거래증감액 — 단위: 백만원, 부호가 포함된 숫자"""


class ProgramArbitrageBalanceResponse(KiwoomResponse, total=False):
    """ka90006 프로그램매매차익잔고추이요청 — ``api.market.program_arbitrage_balance()`` 응답."""

    prm_trde_dfrt_remn_trnsn: list[ProgramArbitrageBalanceItem]
    """프로그램매매차익잔고추이"""


class ProgramTradingByDateItem(TypedDict, total=False):
    """ka90010 프로그램매매추이요청 일자별 — ``prm_trde_trnsn`` 목록의 한 줄."""

    cntr_tm: str
    """체결시간 — YYYYMMDDHHmmss"""
    dfrt_trde_sel: str
    """차익거래매도 — 단위: 백만원"""
    dfrt_trde_buy: str
    """차익거래매수 — 단위: 백만원"""
    dfrt_trde_netprps: str
    """차익거래순매수 — 단위: 백만원, 부호가 포함된 숫자"""
    ndiffpro_trde_sel: str
    """비차익거래매도 — 단위: 백만원"""
    ndiffpro_trde_buy: str
    """비차익거래매수 — 단위: 백만원"""
    ndiffpro_trde_netprps: str
    """비차익거래순매수 — 단위: 백만원, 부호가 포함된 숫자"""
    dfrt_trde_sell_qty: str
    """차익거래매도수량 — 단위: 1000주"""
    dfrt_trde_buy_qty: str
    """차익거래매수수량 — 단위: 1000주"""
    dfrt_trde_netprps_qty: str
    """차익거래순매수수량 — 단위: 1000주, 부호가 포함된 숫자"""
    ndiffpro_trde_sell_qty: str
    """비차익거래매도수량 — 단위: 1000주"""
    ndiffpro_trde_buy_qty: str
    """비차익거래매수수량 — 단위: 1000주"""
    ndiffpro_trde_netprps_qty: str
    """비차익거래순매수수량 — 단위: 1000주, 부호가 포함된 숫자"""
    all_sel: str
    """전체매도 — 단위: 백만원"""
    all_buy: str
    """전체매수 — 단위: 백만원"""
    all_netprps: str
    """전체순매수 — 단위: 백만원, 부호가 포함된 숫자"""
    kospi200: str
    """KOSPI200 — 부호 포함 소수점 둘째 자리까지 포맷된 숫자"""
    basis: str
    """BASIS — 소수점 둘째 자리까지 포맷된 숫자"""


class ProgramTradingByDateResponse(KiwoomResponse, total=False):
    """ka90010 프로그램매매추이요청 일자별 — ``api.market.program_trading_by_date()`` 응답."""

    prm_trde_trnsn: list[ProgramTradingByDateItem]
    """프로그램매매추이"""


class ProgramTradingByStockDayItem(TypedDict, total=False):
    """ka90013 종목일별프로그램매매추이요청 — ``stk_daly_prm_trde_trnsn`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    prm_sell_amt: str
    """프로그램매도금액 — 단위: 백만원"""
    prm_buy_amt: str
    """프로그램매수금액 — 단위: 백만원"""
    prm_netprps_amt: str
    """프로그램순매수금액 — 단위: 백만원, 부호가 포함된 숫자"""
    prm_netprps_amt_irds: str
    """프로그램순매수금액증감 — 단위: 백만원, 부호가 포함된 숫자"""
    prm_sell_qty: str
    """프로그램매도수량 — 단위: 1주"""
    prm_buy_qty: str
    """프로그램매수수량 — 단위: 1주"""
    prm_netprps_qty: str
    """프로그램순매수수량 — 단위: 1주, 부호가 포함된 숫자"""
    prm_netprps_qty_irds: str
    """프로그램순매수수량증감 — 단위: 1주, 부호가 포함된 숫자"""
    base_pric_tm: str
    """기준가시간 — HHmmss"""
    dbrt_trde_rpy_sum: str
    """대차거래상환주수합"""
    remn_rcvord_sum: str
    """잔고수주합"""
    stex_tp: str
    """거래소구분 — KRX , NXT , 통합"""


class ProgramTradingByStockDayResponse(KiwoomResponse, total=False):
    """ka90013 종목일별프로그램매매추이요청 — ``api.market.program_trading_by_stock_day()`` 응답."""

    stk_daly_prm_trde_trnsn: list[ProgramTradingByStockDayItem]
    """종목일별프로그램매매추이"""


class ProgramTradingByStockTimeItem(TypedDict, total=False):
    """ka90008 종목시간별프로그램매매추이요청 — ``stk_tm_prm_trde_trnsn`` 목록의 한 줄."""

    tm: str
    """시간 — HHmmss"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    prm_sell_amt: str
    """프로그램매도금액 — 단위: 백만원"""
    prm_buy_amt: str
    """프로그램매수금액 — 단위: 백만원"""
    prm_netprps_amt: str
    """프로그램순매수금액 — 단위: 백만원, 부호가 포함된 숫자"""
    prm_netprps_amt_irds: str
    """프로그램순매수금액증감 — 단위: 백만원, 부호가 포함된 숫자"""
    prm_sell_qty: str
    """프로그램매도수량 — 단위: 1주"""
    prm_buy_qty: str
    """프로그램매수수량 — 단위: 1주"""
    prm_netprps_qty: str
    """프로그램순매수수량 — 단위: 1주, 부호가 포함된 숫자"""
    prm_netprps_qty_irds: str
    """프로그램순매수수량증감 — 단위: 1주, 부호가 포함된 숫자"""
    base_pric_tm: str
    """기준가시간 — HHmmss"""
    dbrt_trde_rpy_sum: str
    """대차거래상환주수합"""
    remn_rcvord_sum: str
    """잔고수주합"""
    stex_tp: str
    """거래소구분 — KRX , NXT , 통합"""


class ProgramTradingByStockTimeResponse(KiwoomResponse, total=False):
    """ka90008 종목시간별프로그램매매추이요청 — ``api.market.program_trading_by_stock_time()``
    응답."""

    stk_tm_prm_trde_trnsn: list[ProgramTradingByStockTimeItem]
    """종목시간별프로그램매매추이"""


class ProgramTradingByTimeItem(TypedDict, total=False):
    """ka90005 프로그램매매추이요청 시간대별 — ``prm_trde_trnsn`` 목록의 한 줄."""

    cntr_tm: str
    """체결시간 — HHmmss"""
    dfrt_trde_sel: str
    """차익거래매도 — 단위: 백만원"""
    dfrt_trde_buy: str
    """차익거래매수 — 단위: 백만원"""
    dfrt_trde_netprps: str
    """차익거래순매수 — 단위: 백만원, 부호가 포함된 숫자"""
    ndiffpro_trde_sel: str
    """비차익거래매도 — 단위: 백만원"""
    ndiffpro_trde_buy: str
    """비차익거래매수 — 단위: 백만원"""
    ndiffpro_trde_netprps: str
    """비차익거래순매수 — 단위: 백만원, 부호가 포함된 숫자"""
    dfrt_trde_sell_qty: str
    """차익거래매도수량 — 단위: 1000주"""
    dfrt_trde_buy_qty: str
    """차익거래매수수량 — 단위: 1000주"""
    dfrt_trde_netprps_qty: str
    """차익거래순매수수량 — 단위: 1000주, 부호가 포함된 숫자"""
    ndiffpro_trde_sell_qty: str
    """비차익거래매도수량 — 단위: 1000주"""
    ndiffpro_trde_buy_qty: str
    """비차익거래매수수량 — 단위: 1000주"""
    ndiffpro_trde_netprps_qty: str
    """비차익거래순매수수량 — 단위: 1000주, 부호가 포함된 숫자"""
    all_sel: str
    """전체매도 — 단위: 백만원"""
    all_buy: str
    """전체매수 — 단위: 백만원"""
    all_netprps: str
    """전체순매수 — 단위: 백만원, 부호가 포함된 숫자"""
    kospi200: str
    """KOSPI200 — 부호가 포함된 숫자"""
    basis: str
    """BASIS — 소수점 둘째 자리까지 포맷된 숫자"""


class ProgramTradingByTimeResponse(KiwoomResponse, total=False):
    """ka90005 프로그램매매추이요청 시간대별 — ``api.market.program_trading_by_time()`` 응답."""

    prm_trde_trnsn: list[ProgramTradingByTimeItem]
    """프로그램매매추이"""


class RightsIssuePriceItem(TypedDict, total=False):
    """ka10011 신주인수권전체시세요청 — ``newstk_recvrht_mrpr`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    fpr_sel_bid: str
    """최우선매도호가 — 단위: 원, 부호가 포함된 숫자"""
    fpr_buy_bid: str
    """최우선매수호가 — 단위: 원, 부호가 포함된 숫자"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    open_pric: str
    """시가 — 단위: 원, 부호가 포함된 숫자"""
    high_pric: str
    """고가 — 단위: 원, 부호가 포함된 숫자"""
    low_pric: str
    """저가 — 단위: 원, 부호가 포함된 숫자"""


class RightsIssuePriceResponse(KiwoomResponse, total=False):
    """ka10011 신주인수권전체시세요청 — ``api.market.rights_issue_price()`` 응답."""

    newstk_recvrht_mrpr: list[RightsIssuePriceItem]
    """신주인수권시세"""


class StockDailyWeeklyMonthlyItem(TypedDict, total=False):
    """ka10005 주식일주월시분요청 — ``stk_ddwkmm`` 목록의 한 줄."""

    date: str
    """날짜 — YYYYMMDD"""
    open_pric: str
    """시가 — 단위: 원, 부호가 포함된 숫자"""
    high_pric: str
    """고가 — 단위: 원, 부호가 포함된 숫자"""
    low_pric: str
    """저가 — 단위: 원, 부호가 포함된 숫자"""
    close_pric: str
    """종가 — 단위: 원, 부호가 포함된 숫자"""
    pre: str
    """대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    trde_prica: str
    """거래대금 — 단위: 백만원"""
    for_poss: str
    """외인보유 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    for_wght: str
    """외인비중 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    for_netprps: str
    """외인순매수"""
    orgn_netprps: str
    """기관순매수"""
    ind_netprps: str
    """개인순매수"""
    frgn: str
    """외국계 — 단위: 1주, 부호가 포함된 숫자"""
    crd_remn_rt: str
    """신용잔고율"""
    prm: str
    """프로그램 — 단위: 1주, 부호가 포함된 숫자"""


class StockDailyWeeklyMonthlyResponse(KiwoomResponse, total=False):
    """ka10005 주식일주월시분요청 — ``api.market.stock_daily_weekly_monthly()`` 응답."""

    stk_ddwkmm: list[StockDailyWeeklyMonthlyItem]
    """주식일주월시분"""


class StockMinutePriceResponse(KiwoomResponse, total=False):
    """ka10006 주식시분요청 — ``api.market.stock_minute_price()`` 응답."""

    date: str
    """날짜 — YYYYMMDD"""
    open_pric: str
    """시가 — 단위: 원, 부호가 포함된 숫자"""
    high_pric: str
    """고가 — 단위: 원, 부호가 포함된 숫자"""
    low_pric: str
    """저가 — 단위: 원, 부호가 포함된 숫자"""
    close_pric: str
    """종가 — 단위: 원, 부호가 포함된 숫자"""
    pre: str
    """대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    trde_prica: str
    """거래대금 — 단위: 백만원"""
    cntr_str: str
    """체결강도 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""


class StockQuoteResponse(KiwoomResponse, total=False):
    """ka10004 주식호가요청 — ``api.market.stock_quote()`` 응답."""

    bid_req_base_tm: str
    """호가잔량기준시간 — YYYYMMDD"""
    sel_10th_pre_req_pre: str
    """매도10차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_10th_pre_req: str
    """매도10차선잔량 — 단위: 1주"""
    sel_10th_pre_bid: str
    """매도10차선호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_9th_pre_req_pre: str
    """매도9차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_9th_pre_req: str
    """매도9차선잔량 — 단위: 1주"""
    sel_9th_pre_bid: str
    """매도9차선호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_8th_pre_req_pre: str
    """매도8차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_8th_pre_req: str
    """매도8차선잔량 — 단위: 1주"""
    sel_8th_pre_bid: str
    """매도8차선호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_7th_pre_req_pre: str
    """매도7차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_7th_pre_req: str
    """매도7차선잔량 — 단위: 1주"""
    sel_7th_pre_bid: str
    """매도7차선호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_6th_pre_req_pre: str
    """매도6차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_6th_pre_req: str
    """매도6차선잔량 — 단위: 1주"""
    sel_6th_pre_bid: str
    """매도6차선호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_5th_pre_req_pre: str
    """매도5차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_5th_pre_req: str
    """매도5차선잔량 — 단위: 1주"""
    sel_5th_pre_bid: str
    """매도5차선호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_4th_pre_req_pre: str
    """매도4차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_4th_pre_req: str
    """매도4차선잔량 — 단위: 1주"""
    sel_4th_pre_bid: str
    """매도4차선호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_3th_pre_req_pre: str
    """매도3차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_3th_pre_req: str
    """매도3차선잔량 — 단위: 1주"""
    sel_3th_pre_bid: str
    """매도3차선호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_2th_pre_req_pre: str
    """매도2차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_2th_pre_req: str
    """매도2차선잔량 — 단위: 1주"""
    sel_2th_pre_bid: str
    """매도2차선호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_1th_pre_req_pre: str
    """매도1차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    sel_fpr_req: str
    """매도최우선잔량 — 단위: 1주"""
    sel_fpr_bid: str
    """매도최우선호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_fpr_bid: str
    """매수최우선호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_fpr_req: str
    """매수최우선잔량 — 단위: 1주"""
    buy_1th_pre_req_pre: str
    """매수1차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_2th_pre_bid: str
    """매수2차선호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_2th_pre_req: str
    """매수2차선잔량 — 단위: 1주"""
    buy_2th_pre_req_pre: str
    """매수2차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_3th_pre_bid: str
    """매수3차선호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_3th_pre_req: str
    """매수3차선잔량 — 단위: 1주"""
    buy_3th_pre_req_pre: str
    """매수3차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_4th_pre_bid: str
    """매수4차선호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_4th_pre_req: str
    """매수4차선잔량 — 단위: 1주"""
    buy_4th_pre_req_pre: str
    """매수4차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_5th_pre_bid: str
    """매수5차선호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_5th_pre_req: str
    """매수5차선잔량 — 단위: 1주"""
    buy_5th_pre_req_pre: str
    """매수5차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_6th_pre_bid: str
    """매수6차선호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_6th_pre_req: str
    """매수6차선잔량 — 단위: 1주"""
    buy_6th_pre_req_pre: str
    """매수6차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_7th_pre_bid: str
    """매수7차선호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_7th_pre_req: str
    """매수7차선잔량 — 단위: 1주"""
    buy_7th_pre_req_pre: str
    """매수7차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_8th_pre_bid: str
    """매수8차선호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_8th_pre_req: str
    """매수8차선잔량 — 단위: 1주"""
    buy_8th_pre_req_pre: str
    """매수8차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_9th_pre_bid: str
    """매수9차선호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_9th_pre_req: str
    """매수9차선잔량 — 단위: 1주"""
    buy_9th_pre_req_pre: str
    """매수9차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    buy_10th_pre_bid: str
    """매수10차선호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_10th_pre_req: str
    """매수10차선잔량 — 단위: 1주"""
    buy_10th_pre_req_pre: str
    """매수10차선잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    tot_sel_req_jub_pre: str
    """총매도잔량직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    tot_sel_req: str
    """총매도잔량 — 단위: 1주"""
    tot_buy_req: str
    """총매수잔량 — 단위: 1주"""
    tot_buy_req_jub_pre: str
    """총매수잔량직전대비 — 단위: 1주, 부호가 포함된 숫자"""
    ovt_sel_req_pre: str
    """시간외매도잔량대비 — 단위: 1주, 부호가 포함된 숫자"""
    ovt_sel_req: str
    """시간외매도잔량 — 단위: 1주, 시간외 매도호가 총잔량"""
    ovt_buy_req: str
    """시간외매수잔량 — 단위: 1주, 시간외 매수호가 총잔량"""
    ovt_buy_req_pre: str
    """시간외매수잔량대비 — 단위: 1주, 부호가 포함된 숫자, 시간외 매수호가 총잔량 직전대비"""


class GoldSpotDailyChartItem(TypedDict, total=False):
    """ka50081 금현물일봉차트조회요청 — ``gds_day_chart_qry`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위: 원"""
    acc_trde_qty: str
    """누적 거래량 — 단위: 1주"""
    acc_trde_prica: str
    """누적 거래대금 — 단위: 백만원"""
    open_pric: str
    """시가 — 단위: 원"""
    high_pric: str
    """고가 — 단위: 원"""
    low_pric: str
    """저가 — 단위: 원"""
    dt: str
    """일자 — YYYYMMDD"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""


class GoldSpotDailyChartResponse(KiwoomResponse, total=False):
    """ka50081 금현물일봉차트조회요청 — ``api.chart.gold_spot_daily_chart()`` 응답."""

    gds_day_chart_qry: list[GoldSpotDailyChartItem]
    """금현물일봉차트조회"""


class GoldSpotIntradayMinuteChartItem(TypedDict, total=False):
    """ka50092 금현물당일분봉차트조회요청 — ``gds_min_chart_qry`` 목록의 한 줄."""

    cntr_pric: str
    """체결가 — 단위: 원"""
    pred_pre: str
    """전일 대비(원) — 단위: 원"""
    acc_trde_qty: str
    """누적 거래량 — 단위: 1주"""
    acc_trde_prica: str
    """누적 거래대금 — 단위: 백만원"""
    trde_qty: str
    """거래량(체결량) — 단위: 1주"""
    open_pric: str
    """시가 — 단위: 원"""
    high_pric: str
    """고가 — 단위: 원"""
    low_pric: str
    """저가 — 단위: 원"""
    cntr_tm: str
    """체결시간 — YYYYMMDDHHmmss"""
    dt: str
    """일자 — YYYYMMDDHHmmss"""
    pred_pre_sig: str
    """전일대비기호"""


class GoldSpotIntradayMinuteChartResponse(KiwoomResponse, total=False):
    """ka50092 금현물당일분봉차트조회요청 — ``api.chart.gold_spot_intraday_minute_chart()`` 응답."""

    gds_min_chart_qry: list[GoldSpotIntradayMinuteChartItem]
    """금현물일봉차트조회"""


class GoldSpotIntradayTickChartItem(TypedDict, total=False):
    """ka50091 금현물당일틱차트조회요청 — ``gds_tic_chart_qry`` 목록의 한 줄."""

    cntr_pric: str
    """체결가 — 단위: 원"""
    pred_pre: str
    """전일 대비(원) — 단위: 원"""
    trde_qty: str
    """거래량(체결량) — 단위: 1주"""
    open_pric: str
    """시가 — 단위: 원"""
    high_pric: str
    """고가 — 단위: 원"""
    low_pric: str
    """저가 — 단위: 원"""
    cntr_tm: str
    """체결시간 — YYYYMMDDHHmmss"""
    dt: str
    """일자 — YYYYMMDDHHmmss"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""


class GoldSpotIntradayTickChartResponse(KiwoomResponse, total=False):
    """ka50091 금현물당일틱차트조회요청 — ``api.chart.gold_spot_intraday_tick_chart()`` 응답."""

    gds_tic_chart_qry: list[GoldSpotIntradayTickChartItem]
    """금현물일봉차트조회"""


class GoldSpotMinuteChartItem(TypedDict, total=False):
    """ka50080 금현물분봉차트조회요청 — ``gds_min_chart_qry`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위: 원"""
    pred_pre: str
    """전일대비 — 단위: 원"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    open_pric: str
    """시가 — 단위: 원"""
    high_pric: str
    """고가 — 단위: 원"""
    low_pric: str
    """저가 — 단위: 원"""
    cntr_tm: str
    """체결시간 — YYYYMMDDHHmmss"""
    dt: str
    """일자 — YYYYMMDDHHmmss"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""


class GoldSpotMinuteChartResponse(KiwoomResponse, total=False):
    """ka50080 금현물분봉차트조회요청 — ``api.chart.gold_spot_minute_chart()`` 응답."""

    gds_min_chart_qry: list[GoldSpotMinuteChartItem]
    """금현물분봉차트조회"""


class GoldSpotMonthlyChartItem(TypedDict, total=False):
    """ka50083 금현물월봉차트조회요청 — ``gds_month_chart_qry`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위: 원"""
    acc_trde_qty: str
    """누적 거래량 — 단위: 1주"""
    acc_trde_prica: str
    """누적 거래대금 — 단위: 원"""
    open_pric: str
    """시가 — 단위: 원"""
    high_pric: str
    """고가 — 단위: 원"""
    low_pric: str
    """저가 — 단위: 원"""
    dt: str
    """일자 — YYYYMMDDHHmmss"""


class GoldSpotMonthlyChartResponse(KiwoomResponse, total=False):
    """ka50083 금현물월봉차트조회요청 — ``api.chart.gold_spot_monthly_chart()`` 응답."""

    gds_month_chart_qry: list[GoldSpotMonthlyChartItem]
    """금현물일봉차트조회"""


class GoldSpotTickChartItem(TypedDict, total=False):
    """ka50079 금현물틱차트조회요청 — ``gds_tic_chart_qry`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위: 원"""
    pred_pre: str
    """전일대비 — 단위: 원"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    open_pric: str
    """시가 — 단위: 원"""
    high_pric: str
    """고가 — 단위: 원"""
    low_pric: str
    """저가 — 단위: 원"""
    cntr_tm: str
    """체결시간 — YYYYMMDDHHmmss"""
    dt: str
    """일자 — YYYYMMDDHHmmss"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""


class GoldSpotTickChartResponse(KiwoomResponse, total=False):
    """ka50079 금현물틱차트조회요청 — ``api.chart.gold_spot_tick_chart()`` 응답."""

    gds_tic_chart_qry: list[GoldSpotTickChartItem]
    """금현물틱차트조회"""


class GoldSpotWeeklyChartItem(TypedDict, total=False):
    """ka50082 금현물주봉차트조회요청 — ``gds_week_chart_qry`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위: 원"""
    acc_trde_qty: str
    """누적 거래량 — 단위: 1주"""
    acc_trde_prica: str
    """누적 거래대금 — 단위: 백만원"""
    open_pric: str
    """시가 — 단위: 원"""
    high_pric: str
    """고가 — 단위: 원"""
    low_pric: str
    """저가 — 단위: 원"""
    dt: str
    """일자 — YYYYMMDDHHmmss"""


class GoldSpotWeeklyChartResponse(KiwoomResponse, total=False):
    """ka50082 금현물주봉차트조회요청 — ``api.chart.gold_spot_weekly_chart()`` 응답."""

    gds_week_chart_qry: list[GoldSpotWeeklyChartItem]
    """금현물일봉차트조회"""


class IndustryDailyChartItem(TypedDict, total=False):
    """ka20006 업종일봉조회요청 — ``inds_dt_pole_qry`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    trde_qty: str
    """거래량 — 단위: 1주"""
    dt: str
    """일자 — YYYYMMDD"""
    open_pric: str
    """시가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    high_pric: str
    """고가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    low_pric: str
    """저가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    trde_prica: str
    """거래대금 — 단위: 백만원"""


class IndustryDailyChartResponse(KiwoomResponse, total=False):
    """ka20006 업종일봉조회요청 — ``api.chart.industry_daily_chart()`` 응답."""

    inds_cd: str
    """업종코드"""
    inds_dt_pole_qry: list[IndustryDailyChartItem]
    """업종일봉조회"""


class IndustryMinuteChartItem(TypedDict, total=False):
    """ka20005 업종분봉조회요청 — ``inds_min_pole_qry`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    trde_qty: str
    """거래량"""
    cntr_tm: str
    """체결시간"""
    open_pric: str
    """시가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    high_pric: str
    """고가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    low_pric: str
    """저가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    pred_pre: str
    """전일대비 — 현재가 - 전일종가"""
    pred_pre_sig: str
    """전일대비 기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""


class IndustryMinuteChartResponse(KiwoomResponse, total=False):
    """ka20005 업종분봉조회요청 — ``api.chart.industry_minute_chart()`` 응답."""

    inds_cd: str
    """업종코드"""
    inds_min_pole_qry: list[IndustryMinuteChartItem]
    """업종분봉조회"""


class IndustryMonthlyChartItem(TypedDict, total=False):
    """ka20008 업종월봉조회요청 — ``inds_mth_pole_qry`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    trde_qty: str
    """거래량 — 단위: 1주"""
    dt: str
    """일자 — YYYYMMDD"""
    open_pric: str
    """시가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    high_pric: str
    """고가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    low_pric: str
    """저가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    trde_prica: str
    """거래대금"""


class IndustryMonthlyChartResponse(KiwoomResponse, total=False):
    """ka20008 업종월봉조회요청 — ``api.chart.industry_monthly_chart()`` 응답."""

    inds_cd: str
    """업종코드"""
    inds_mth_pole_qry: list[IndustryMonthlyChartItem]
    """업종월봉조회"""


class IndustryTickChartItem(TypedDict, total=False):
    """ka20004 업종틱차트조회요청 — ``inds_tic_chart_qry`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    trde_qty: str
    """거래량 — 단위: 1주"""
    cntr_tm: str
    """체결시간 — YYYYMMDDHHmmss"""
    open_pric: str
    """시가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    high_pric: str
    """고가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    low_pric: str
    """저가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    pred_pre: str
    """전일대비 — 현재가 - 전일종가"""
    pred_pre_sig: str
    """전일대비 기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""


class IndustryTickChartResponse(KiwoomResponse, total=False):
    """ka20004 업종틱차트조회요청 — ``api.chart.industry_tick_chart()`` 응답."""

    inds_cd: str
    """업종코드"""
    inds_tic_chart_qry: list[IndustryTickChartItem]
    """업종틱차트조회"""


class IndustryWeeklyChartItem(TypedDict, total=False):
    """ka20007 업종주봉조회요청 — ``inds_stk_pole_qry`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    trde_qty: str
    """거래량 — 단위: 1주"""
    dt: str
    """일자 — YYYYMMDD"""
    open_pric: str
    """시가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    high_pric: str
    """고가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    low_pric: str
    """저가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    trde_prica: str
    """거래대금 — 단위: 백만원"""


class IndustryWeeklyChartResponse(KiwoomResponse, total=False):
    """ka20007 업종주봉조회요청 — ``api.chart.industry_weekly_chart()`` 응답."""

    inds_cd: str
    """업종코드"""
    inds_stk_pole_qry: list[IndustryWeeklyChartItem]
    """업종주봉조회"""


class IndustryYearlyChartItem(TypedDict, total=False):
    """ka20019 업종년봉조회요청 — ``inds_yr_pole_qry`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    trde_qty: str
    """거래량 — 단위: 1주"""
    dt: str
    """일자 — YYYYMMDD"""
    open_pric: str
    """시가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    high_pric: str
    """고가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    low_pric: str
    """저가 — 단위: 지수 ※ 지수 값은 소수점 제거 된 100배 값으로 제공됩니다."""
    trde_prica: str
    """거래대금 — 단위: 백만원"""


class IndustryYearlyChartResponse(KiwoomResponse, total=False):
    """ka20019 업종년봉조회요청 — ``api.chart.industry_yearly_chart()`` 응답."""

    inds_cd: str
    """업종코드"""
    inds_yr_pole_qry: list[IndustryYearlyChartItem]
    """업종년봉조회"""


class IntradayInvestorChartItem(TypedDict, total=False):
    """ka10064 장중투자자별매매차트요청 — ``opmr_invsr_trde_chart`` 목록의 한 줄."""

    tm: str
    """시간 — HHmmss"""
    frgnr_invsr: str
    """외국인투자자 — 단위: 1주 혹은 백만원(amt_qty_tp파라미터로 설정)"""
    orgn: str
    """기관계 — 단위: 1주 혹은 백만원(amt_qty_tp파라미터로 설정)"""
    invtrt: str
    """투신 — 단위: 1주 혹은 백만원(amt_qty_tp파라미터로 설정)"""
    insrnc: str
    """보험 — 단위: 1주 혹은 백만원(amt_qty_tp파라미터로 설정)"""
    bank: str
    """은행 — 단위: 1주 혹은 백만원(amt_qty_tp파라미터로 설정)"""
    penfnd_etc: str
    """연기금등 — 단위: 1주 혹은 백만원(amt_qty_tp파라미터로 설정)"""
    etc_corp: str
    """기타법인 — 단위: 1주 혹은 백만원(amt_qty_tp파라미터로 설정)"""
    natn: str
    """국가 — 단위: 1주 혹은 백만원(amt_qty_tp파라미터로 설정)"""


class IntradayInvestorChartResponse(KiwoomResponse, total=False):
    """ka10064 장중투자자별매매차트요청 — ``api.chart.intraday_investor_chart()`` 응답."""

    opmr_invsr_trde_chart: list[IntradayInvestorChartItem]
    """장중투자자별매매차트"""


class InvestorInstitutionChartItem(TypedDict, total=False):
    """ka10060 종목별투자자기관별차트요청 — ``stk_invsr_orgn_chart`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    acc_trde_prica: str
    """누적거래대금 — 단위: 백만원"""
    ind_invsr: str
    """개인투자자 — 단위: 백만원"""
    frgnr_invsr: str
    """외국인투자자 — 단위: 백만원"""
    orgn: str
    """기관계 — 단위: 백만원"""
    fnnc_invt: str
    """금융투자 — 단위: 백만원"""
    insrnc: str
    """보험 — 단위: 백만원"""
    invtrt: str
    """투신 — 단위: 백만원"""
    etc_fnnc: str
    """기타금융 — 단위: 백만원"""
    bank: str
    """은행 — 단위: 백만원"""
    penfnd_etc: str
    """연기금등 — 단위: 백만원"""
    samo_fund: str
    """사모펀드 — 단위: 백만원"""
    natn: str
    """국가 — 단위: 백만원"""
    etc_corp: str
    """기타법인 — 단위: 백만원"""
    natfor: str
    """내외국인 — 단위: 백만원"""


class InvestorInstitutionChartResponse(KiwoomResponse, total=False):
    """ka10060 종목별투자자기관별차트요청 — ``api.chart.investor_institution_chart()`` 응답."""

    stk_invsr_orgn_chart: list[InvestorInstitutionChartItem]
    """종목별투자자기관별차트"""


class StockDailyChartItem(TypedDict, total=False):
    """ka10081 주식일봉차트조회요청 — ``stk_dt_pole_chart_qry`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위: 원"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    trde_prica: str
    """거래대금 — 단위: 백만원"""
    dt: str
    """일자 — YYYYMMDD"""
    open_pric: str
    """시가 — 단위: 원"""
    high_pric: str
    """고가 — 단위: 원"""
    low_pric: str
    """저가 — 단위: 원"""
    pred_pre: str
    """전일대비 — 현재가 - 전일종가"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    trde_tern_rt: str
    """거래회전율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class StockDailyChartResponse(KiwoomResponse, total=False):
    """ka10081 주식일봉차트조회요청 — ``api.chart.stock_daily_chart()`` 응답."""

    stk_cd: str
    """종목코드"""
    stk_dt_pole_chart_qry: list[StockDailyChartItem]
    """주식일봉차트조회"""


class StockMinuteChartItem(TypedDict, total=False):
    """ka10080 주식분봉차트조회요청 — ``stk_min_pole_chart_qry`` 목록의 한 줄."""

    cur_prc: str
    """현재가(종가) — 단위: 원, 부호가 포함된 숫자"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    cntr_tm: str
    """체결시간 — YYYYMMDDHHmmss"""
    open_pric: str
    """시가 — 단위: 원, 부호가 포함된 숫자"""
    high_pric: str
    """고가 — 단위: 원, 부호가 포함된 숫자"""
    low_pric: str
    """저가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre: str
    """전일대비 — 현재가 - 전일종가"""
    pred_pre_sig: str
    """전일대비 기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""


class StockMinuteChartResponse(KiwoomResponse, total=False):
    """ka10080 주식분봉차트조회요청 — ``api.chart.stock_minute_chart()`` 응답."""

    stk_cd: str
    """종목코드"""
    stk_min_pole_chart_qry: list[StockMinuteChartItem]
    """주식분봉차트조회"""


class StockMonthlyChartItem(TypedDict, total=False):
    """ka10083 주식월봉차트조회요청 — ``stk_mth_pole_chart_qry`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위: 원"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    trde_prica: str
    """거래대금 — 단위: 원"""
    dt: str
    """일자 — YYYYMMDD"""
    open_pric: str
    """시가 — 단위: 원"""
    high_pric: str
    """고가 — 단위: 원"""
    low_pric: str
    """저가 — 단위: 원"""
    pred_pre: str
    """전일대비 — 현재가 - 전일종가"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    trde_tern_rt: str
    """거래회전율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class StockMonthlyChartResponse(KiwoomResponse, total=False):
    """ka10083 주식월봉차트조회요청 — ``api.chart.stock_monthly_chart()`` 응답."""

    stk_cd: str
    """종목코드"""
    stk_mth_pole_chart_qry: list[StockMonthlyChartItem]
    """주식월봉차트조회"""


class StockTickChartItem(TypedDict, total=False):
    """ka10079 주식틱차트조회요청 — ``stk_tic_chart_qry`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위: 원"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    cntr_tm: str
    """체결시간 — YYYYMMDDHHmmss"""
    open_pric: str
    """시가 — 단위: 원"""
    high_pric: str
    """고가 — 단위: 원"""
    low_pric: str
    """저가 — 단위: 원"""
    pred_pre: str
    """전일대비 — 현재가 - 전일종가"""
    pred_pre_sig: str
    """전일대비 기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""


class StockTickChartResponse(KiwoomResponse, total=False):
    """ka10079 주식틱차트조회요청 — ``api.chart.stock_tick_chart()`` 응답."""

    stk_cd: str
    """종목코드"""
    last_tic_cnt: str
    """마지막틱갯수"""
    stk_tic_chart_qry: list[StockTickChartItem]
    """주식틱차트조회"""


class StockWeeklyChartItem(TypedDict, total=False):
    """ka10082 주식주봉차트조회요청 — ``stk_stk_pole_chart_qry`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위: 원"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    trde_prica: str
    """거래대금 — 단위: 원"""
    dt: str
    """일자 — YYYYMMDD"""
    open_pric: str
    """시가 — 단위: 원"""
    high_pric: str
    """고가 — 단위: 원"""
    low_pric: str
    """저가 — 단위: 원"""
    pred_pre: str
    """전일대비 — 현재가 - 전일종가"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    trde_tern_rt: str
    """거래회전율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class StockWeeklyChartResponse(KiwoomResponse, total=False):
    """ka10082 주식주봉차트조회요청 — ``api.chart.stock_weekly_chart()`` 응답."""

    stk_cd: str
    """종목코드"""
    stk_stk_pole_chart_qry: list[StockWeeklyChartItem]
    """주식주봉차트조회"""


class StockYearlyChartItem(TypedDict, total=False):
    """ka10094 주식년봉차트조회요청 — ``stk_yr_pole_chart_qry`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위: 원"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    trde_prica: str
    """거래대금 — 단위: 원"""
    dt: str
    """일자 — YYYYMMDD"""
    open_pric: str
    """시가 — 단위: 원"""
    high_pric: str
    """고가 — 단위: 원"""
    low_pric: str
    """저가 — 단위: 원"""


class StockYearlyChartResponse(KiwoomResponse, total=False):
    """ka10094 주식년봉차트조회요청 — ``api.chart.stock_yearly_chart()`` 응답."""

    stk_cd: str
    """종목코드"""
    stk_yr_pole_chart_qry: list[StockYearlyChartItem]
    """주식년봉차트조회"""


class BuyOrderResponse(KiwoomResponse, total=False):
    """kt10000 주식 매수주문 — ``api.order.buy_order()`` 응답."""

    ord_no: str
    """주문번호 — 7자리 주문번호"""
    dmst_stex_tp: str
    """국내거래소구분 — KRX, NXT, SOR"""


class CancelOrderResponse(KiwoomResponse, total=False):
    """kt10003 주식 취소주문 — ``api.order.cancel_order()`` 응답."""

    ord_no: str
    """주문번호 — 새 주문번호"""
    base_orig_ord_no: str
    """모주문번호 — 원 주문번호"""
    cncl_qty: str
    """취소수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""


class GoldSpotBuyOrderResponse(KiwoomResponse, total=False):
    """kt50000 금현물 매수주문 — ``api.order.gold_spot_buy_order()`` 응답."""

    ord_no: str
    """주문번호 — 7자리 주문번호"""


class GoldSpotCancelOrderResponse(KiwoomResponse, total=False):
    """kt50003 금현물 취소주문 — ``api.order.gold_spot_cancel_order()`` 응답."""

    ord_no: str
    """주문번호 — 새 주문번호"""
    base_orig_ord_no: str
    """모주문번호 — 원 주문번호"""
    cncl_qty: str
    """취소수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""


class GoldSpotModifyOrderResponse(KiwoomResponse, total=False):
    """kt50002 금현물 정정주문 — ``api.order.gold_spot_modify_order()`` 응답."""

    ord_no: str
    """주문번호 — 새 주문번호"""
    base_orig_ord_no: str
    """모주문번호 — 원 주문번호"""
    mdfy_qty: str
    """정정수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""


class GoldSpotSellOrderResponse(KiwoomResponse, total=False):
    """kt50001 금현물 매도주문 — ``api.order.gold_spot_sell_order()`` 응답."""

    ord_no: str
    """주문번호 — 7자리 주문번호"""


class ModifyOrderResponse(KiwoomResponse, total=False):
    """kt10002 주식 정정주문 — ``api.order.modify_order()`` 응답."""

    ord_no: str
    """주문번호 — 새 주문번호"""
    base_orig_ord_no: str
    """모주문번호 — 원 주문번호"""
    mdfy_qty: str
    """정정수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    dmst_stex_tp: str
    """국내거래소구분 — KRX, NXT, SOR"""


class SellOrderResponse(KiwoomResponse, total=False):
    """kt10001 주식 매도주문 — ``api.order.sell_order()`` 응답."""

    ord_no: str
    """주문번호 — 7자리 주문번호"""
    dmst_stex_tp: str
    """국내거래소구분 — KRX, NXT, SOR"""


class MarginBuyOrderResponse(KiwoomResponse, total=False):
    """kt10006 신용 매수주문 — ``api.credit_order.margin_buy_order()`` 응답."""

    ord_no: str
    """주문번호 — 7자리 주문번호"""
    dmst_stex_tp: str
    """국내거래소구분 — KRX, NXT, SOR"""


class MarginCancelOrderResponse(KiwoomResponse, total=False):
    """kt10009 신용 취소주문 — ``api.credit_order.margin_cancel_order()`` 응답."""

    ord_no: str
    """주문번호 — 새 주문번호"""
    base_orig_ord_no: str
    """모주문번호 — 원 주문번호"""
    cncl_qty: str
    """취소수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""


class MarginModifyOrderResponse(KiwoomResponse, total=False):
    """kt10008 신용 정정주문 — ``api.credit_order.margin_modify_order()`` 응답."""

    ord_no: str
    """주문번호 — 새 주문번호"""
    base_orig_ord_no: str
    """모주문번호 — 원 주문번호"""
    mdfy_qty: str
    """정정수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    dmst_stex_tp: str
    """국내거래소구분 — KRX, NXT, SOR"""


class MarginSellOrderResponse(KiwoomResponse, total=False):
    """kt10007 신용 매도주문 — ``api.credit_order.margin_sell_order()`` 응답."""

    ord_no: str
    """주문번호 — 7자리 주문번호"""
    dmst_stex_tp: str
    """국내거래소구분 — KRX, NXT, SOR"""


class AfterHoursChangeRateRankItem(TypedDict, total=False):
    """ka10098 시간외단일가등락율순위요청 — ``ovt_sigpric_flu_rt_rank`` 목록의 한 줄."""

    rank: str
    """순위"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_tot_req: str
    """매도총잔량 — 단위: 1주"""
    buy_tot_req: str
    """매수총잔량 — 단위: 1주"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    acc_trde_prica: str
    """누적거래대금 — 단위: 백만원"""
    tdy_close_pric: str
    """당일종가 — 단위: 원"""
    tdy_close_pric_flu_rt: str
    """당일종가등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class AfterHoursChangeRateRankResponse(KiwoomResponse, total=False):
    """ka10098 시간외단일가등락율순위요청 — ``api.ranking.after_hours_change_rate_rank()`` 응답."""

    ovt_sigpric_flu_rt_rank: list[AfterHoursChangeRateRankItem]
    """시간외단일가등락율순위"""


class BrokerRankingByStockItem(TypedDict, total=False):
    """ka10038 종목별증권사순위요청 — ``stk_sec_rank`` 목록의 한 줄."""

    rank: str
    """순위"""
    mmcm_nm: str
    """회원사명"""
    buy_qty: str
    """매수수량 — 단위: 1주, 부호가 포함된 숫자"""
    sell_qty: str
    """매도수량 — 단위: 1주, 부호가 포함된 숫자"""
    acc_netprps_qty: str
    """누적순매수수량 — 단위: 1주, 부호가 포함된 숫자"""


class BrokerRankingByStockResponse(KiwoomResponse, total=False):
    """ka10038 종목별증권사순위요청 — ``api.ranking.broker_ranking_by_stock()`` 응답."""

    rank_1: str
    """기간별 누적 매수량 — 단위: 1주, 부호가 포함된 숫자"""
    rank_2: str
    """기간별 누적 매도량 — 단위: 1주, 부호가 포함된 숫자"""
    rank_3: str
    """기간별 누적 순매수 — 단위: 1주, 부호가 포함된 숫자"""
    prid_trde_qty: str
    """기간중거래량 — 단위: 1주"""
    stk_sec_rank: list[BrokerRankingByStockItem]
    """종목별증권사순위"""


class DepartedBrokersTodayItem(TypedDict, total=False):
    """ka10053 당일상위이탈원요청 — ``tdy_upper_scesn_ori`` 목록의 한 줄."""

    sel_scesn_tm: str
    """매도이탈시간 — HHmmss"""
    sell_qty: str
    """매도수량 — 단위: 1주"""
    sel_upper_scesn_ori: str
    """매도상위이탈원"""
    buy_scesn_tm: str
    """매수이탈시간 — HHmmss"""
    buy_qty: str
    """매수수량 — 단위: 1주"""
    buy_upper_scesn_ori: str
    """매수상위이탈원"""
    qry_dt: str
    """조회일자"""
    qry_tm: str
    """조회시간"""


class DepartedBrokersTodayResponse(KiwoomResponse, total=False):
    """ka10053 당일상위이탈원요청 — ``api.ranking.departed_brokers_today()`` 응답."""

    tdy_upper_scesn_ori: list[DepartedBrokersTodayItem]
    """당일상위이탈원"""


class MainBrokersTodayItem(TypedDict, total=False):
    """ka10040 당일주요거래원요청 — ``tdy_main_trde_ori`` 목록의 한 줄."""

    sel_scesn_tm: str
    """매도이탈시간"""
    sell_qty: str
    """매도수량"""
    sel_upper_scesn_ori: str
    """매도상위이탈원"""
    buy_scesn_tm: str
    """매수이탈시간"""
    buy_qty: str
    """매수수량"""
    buy_upper_scesn_ori: str
    """매수상위이탈원"""
    qry_dt: str
    """조회일자"""
    qry_tm: str
    """조회시간"""


class MainBrokersTodayResponse(KiwoomResponse, total=False):
    """ka10040 당일주요거래원요청 — ``api.ranking.main_brokers_today()`` 응답."""

    sel_trde_ori_irds_1: str
    """매도거래원별증감1 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_qty_1: str
    """매도거래원수량1 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_1: str
    """매도거래원1"""
    sel_trde_ori_cd_1: str
    """매도거래원코드1"""
    buy_trde_ori_1: str
    """매수거래원1"""
    buy_trde_ori_cd_1: str
    """매수거래원코드1"""
    buy_trde_ori_qty_1: str
    """매수거래원수량1 — 단위: 1주, 부호가 포함된 숫자"""
    buy_trde_ori_irds_1: str
    """매수거래원별증감1 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_irds_2: str
    """매도거래원별증감2 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_qty_2: str
    """매도거래원수량2 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_2: str
    """매도거래원2"""
    sel_trde_ori_cd_2: str
    """매도거래원코드2"""
    buy_trde_ori_2: str
    """매수거래원2"""
    buy_trde_ori_cd_2: str
    """매수거래원코드2"""
    buy_trde_ori_qty_2: str
    """매수거래원수량2 — 단위: 1주, 부호가 포함된 숫자"""
    buy_trde_ori_irds_2: str
    """매수거래원별증감2 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_irds_3: str
    """매도거래원별증감3 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_qty_3: str
    """매도거래원수량3 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_3: str
    """매도거래원3"""
    sel_trde_ori_cd_3: str
    """매도거래원코드3"""
    buy_trde_ori_3: str
    """매수거래원3"""
    buy_trde_ori_cd_3: str
    """매수거래원코드3"""
    buy_trde_ori_qty_3: str
    """매수거래원수량3 — 단위: 1주, 부호가 포함된 숫자"""
    buy_trde_ori_irds_3: str
    """매수거래원별증감3 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_irds_4: str
    """매도거래원별증감4 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_qty_4: str
    """매도거래원수량4 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_4: str
    """매도거래원4"""
    sel_trde_ori_cd_4: str
    """매도거래원코드4"""
    buy_trde_ori_4: str
    """매수거래원4"""
    buy_trde_ori_cd_4: str
    """매수거래원코드4"""
    buy_trde_ori_qty_4: str
    """매수거래원수량4 — 단위: 1주, 부호가 포함된 숫자"""
    buy_trde_ori_irds_4: str
    """매수거래원별증감4 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_irds_5: str
    """매도거래원별증감5 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_qty_5: str
    """매도거래원수량5 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_ori_5: str
    """매도거래원5"""
    sel_trde_ori_cd_5: str
    """매도거래원코드5"""
    buy_trde_ori_5: str
    """매수거래원5"""
    buy_trde_ori_cd_5: str
    """매수거래원코드5"""
    buy_trde_ori_qty_5: str
    """매수거래원수량5 — 단위: 1주, 부호가 포함된 숫자"""
    buy_trde_ori_irds_5: str
    """매수거래원별증감5 — 단위: 1주, 부호가 포함된 숫자"""
    frgn_sel_prsm_sum_chang: str
    """외국계매도추정합변동 — 단위: 1주, 부호가 포함된 숫자"""
    frgn_sel_prsm_sum: str
    """외국계매도추정합 — 단위: 1주, 부호가 포함된 숫자"""
    frgn_buy_prsm_sum: str
    """외국계매수추정합 — 단위: 1주, 부호가 포함된 숫자"""
    frgn_buy_prsm_sum_chang: str
    """외국계매수추정합변동 — 단위: 1주, 부호가 포함된 숫자"""
    tdy_main_trde_ori: list[MainBrokersTodayItem]
    """당일주요거래원"""


class SameDayNetBuyingRankItem(TypedDict, total=False):
    """ka10062 동일순매매순위요청 — ``eql_nettrde_rank`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    rank: str
    """순위"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    orgn_nettrde_qty: str
    """기관순매매수량 — 단위: 1주 혹은 1000주(unit_tp파라미터로 설정), 부호가 포함된 숫자"""
    orgn_nettrde_amt: str
    """기관순매매금액 — 단위: 백만원, 부호가 포함된 숫자"""
    orgn_nettrde_avg_pric: str
    """기관순매매평균가 — 단위: 백만원"""
    for_nettrde_qty: str
    """외인순매매수량 — 단위: 1주 혹은 1000주(unit_tp파라미터로 설정), 부호가 포함된 숫자"""
    for_nettrde_amt: str
    """외인순매매금액 — 단위: 백만원, 부호가 포함된 숫자"""
    for_nettrde_avg_pric: str
    """외인순매매평균가 — 단위: 백만원"""
    nettrde_qty: str
    """순매매수량 — 단위: 1주 혹은 1000주(unit_tp파라미터로 설정), 부호가 포함된 숫자"""
    nettrde_amt: str
    """순매매금액 — 단위: 백만원, 부호가 포함된 숫자"""


class SameDayNetBuyingRankResponse(KiwoomResponse, total=False):
    """ka10062 동일순매매순위요청 — ``api.ranking.same_day_net_buying_rank()`` 응답."""

    eql_nettrde_rank: list[SameDayNetBuyingRankItem]
    """동일순매매순위"""


class SuddenOrderBookIncreaseItem(TypedDict, total=False):
    """ka10021 호가잔량급증요청 — ``bid_req_sdnin`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    int: str
    """기준량 — 단위: 1주"""
    now: str
    """현재 — 단위: 1주"""
    sdnin_qty: str
    """급증수량 — 단위: 1주"""
    sdnin_rt: str
    """급증률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    tot_buy_qty: str
    """총매수량 — 단위: 1주"""


class SuddenOrderBookIncreaseResponse(KiwoomResponse, total=False):
    """ka10021 호가잔량급증요청 — ``api.ranking.sudden_order_book_increase()`` 응답."""

    bid_req_sdnin: list[SuddenOrderBookIncreaseItem]
    """호가잔량급증"""


class SuddenOrderRatioIncreaseItem(TypedDict, total=False):
    """ka10022 잔량율급증요청 — ``req_rt_sdnin`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    int: str
    """기준률 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    now_rt: str
    """현재비율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    sdnin_rt: str
    """급증률 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    tot_sel_req: str
    """총매도잔량 — 단위: 1주"""
    tot_buy_req: str
    """총매수잔량 — 단위: 1주"""


class SuddenOrderRatioIncreaseResponse(KiwoomResponse, total=False):
    """ka10022 잔량율급증요청 — ``api.ranking.sudden_order_ratio_increase()`` 응답."""

    req_rt_sdnin: list[SuddenOrderRatioIncreaseItem]
    """잔량율급증"""


class SuddenVolumeIncreaseItem(TypedDict, total=False):
    """ka10023 거래량급증요청 — ``trde_qty_sdnin`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    prev_trde_qty: str
    """이전거래량 — 단위: 1주"""
    now_trde_qty: str
    """현재거래량 — 단위: 1주"""
    sdnin_qty: str
    """급증량 — 단위: 1주, 부호가 포함된 숫자"""
    sdnin_rt: str
    """급증률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class SuddenVolumeIncreaseResponse(KiwoomResponse, total=False):
    """ka10023 거래량급증요청 — ``api.ranking.sudden_volume_increase()`` 응답."""

    trde_qty_sdnin: list[SuddenVolumeIncreaseItem]
    """거래량급증"""


class TopBrokerByStockItem(TypedDict, total=False):
    """ka10039 증권사별매매상위요청 — ``sec_trde_upper`` 목록의 한 줄."""

    rank: str
    """순위"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    prid_stkpc_flu: str
    """기간중주가등락 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    prid_trde_qty: str
    """기간중거래량 — 단위: 1주"""
    netprps: str
    """순매수 — 단위: 1주, 부호가 포함된 숫자"""
    buy_trde_qty: str
    """매수거래량 — 단위: 1주, 부호가 포함된 숫자"""
    sel_trde_qty: str
    """매도거래량 — 단위: 1주, 부호가 포함된 숫자"""
    netprps_amt: str
    """순매수금액 — 단위: 천원, 부호가 포함된 숫자"""
    buy_amt: str
    """매수금액 — 단위: 천원, 부호가 포함된 숫자"""
    sell_amt: str
    """매도금액 — 단위: 천원, 부호가 포함된 숫자"""


class TopBrokerByStockResponse(KiwoomResponse, total=False):
    """ka10039 증권사별매매상위요청 — ``api.ranking.top_broker_by_stock()`` 응답."""

    sec_trde_upper: list[TopBrokerByStockItem]
    """증권사별매매상위"""


class TopChangeRateItem(TypedDict, total=False):
    """ka10027 전일대비등락률상위요청 — ``pred_pre_flu_rt_upper`` 목록의 한 줄."""

    stk_cls: str
    """종목분류"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_req: str
    """매도잔량 — 단위: 1주"""
    buy_req: str
    """매수잔량 — 단위: 1주"""
    now_trde_qty: str
    """현재거래량 — 단위: 1주"""
    cntr_str: str
    """체결강도 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    cnt: str
    """횟수"""


class TopChangeRateResponse(KiwoomResponse, total=False):
    """ka10027 전일대비등락률상위요청 — ``api.ranking.top_change_rate()`` 응답."""

    pred_pre_flu_rt_upper: list[TopChangeRateItem]
    """전일대비등락률상위"""


class TopCreditRatioItem(TypedDict, total=False):
    """ka10033 신용비율상위요청 — ``crd_rt_upper`` 목록의 한 줄."""

    stk_infr: str
    """종목정보"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    crd_rt: str
    """신용비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_req: str
    """매도잔량 — 단위: 1주"""
    buy_req: str
    """매수잔량 — 단위: 1주"""
    now_trde_qty: str
    """현재거래량 — 단위: 1주"""


class TopCreditRatioResponse(KiwoomResponse, total=False):
    """ka10033 신용비율상위요청 — ``api.ranking.top_credit_ratio()`` 응답."""

    crd_rt_upper: list[TopCreditRatioItem]
    """신용비율상위"""


class TopExpectedChangeRateItem(TypedDict, total=False):
    """ka10029 예상체결등락률상위요청 — ``exp_cntr_flu_rt_upper`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    exp_cntr_pric: str
    """예상체결가 — 단위: 원, 부호가 포함된 숫자"""
    base_pric: str
    """기준가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    exp_cntr_qty: str
    """예상체결량 — 단위: 1주"""
    sel_req: str
    """매도잔량 — 단위: 1주"""
    sel_bid: str
    """매도호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_bid: str
    """매수호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_req: str
    """매수잔량 — 단위: 1주"""


class TopExpectedChangeRateResponse(KiwoomResponse, total=False):
    """ka10029 예상체결등락률상위요청 — ``api.ranking.top_expected_change_rate()`` 응답."""

    exp_cntr_flu_rt_upper: list[TopExpectedChangeRateItem]
    """예상체결등락률상위"""


class TopForeignBrokerTradingItem(TypedDict, total=False):
    """ka10037 외국계창구매매상위요청 — ``frgn_wicket_trde_upper`` 목록의 한 줄."""

    rank: str
    """순위"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_trde_qty: str
    """매도거래량 — 단위: 1주, 부호가 포함된 숫자"""
    buy_trde_qty: str
    """매수거래량 — 단위: 1주, 부호가 포함된 숫자"""
    netprps_trde_qty: str
    """순매수거래량 — 단위: 1주, 부호가 포함된 숫자"""
    netprps_prica: str
    """순매수대금 — 단위: 백만원"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    trde_prica: str
    """거래대금 — 단위: 백만원"""


class TopForeignBrokerTradingResponse(KiwoomResponse, total=False):
    """ka10037 외국계창구매매상위요청 — ``api.ranking.top_foreign_broker_trading()`` 응답."""

    frgn_wicket_trde_upper: list[TopForeignBrokerTradingItem]
    """외국계창구매매상위"""


class TopForeignConsecutiveBuyItem(TypedDict, total=False):
    """ka10035 외인연속순매매상위요청 — ``for_cont_nettrde_upper`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    dm1: str
    """D-1 — 단위: 1주, 부호가 포함된 숫자"""
    dm2: str
    """D-2 — 단위: 1주, 부호가 포함된 숫자"""
    dm3: str
    """D-3 — 단위: 1주, 부호가 포함된 숫자"""
    tot: str
    """합계 — 단위: 1주, 부호가 포함된 숫자"""
    limit_exh_rt: str
    """한도소진율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    pred_pre_1: str
    """전일대비1"""
    pred_pre_2: str
    """전일대비2"""
    pred_pre_3: str
    """전일대비3"""


class TopForeignConsecutiveBuyResponse(KiwoomResponse, total=False):
    """ka10035 외인연속순매매상위요청 — ``api.ranking.top_foreign_consecutive_buy()`` 응답."""

    for_cont_nettrde_upper: list[TopForeignConsecutiveBuyItem]
    """외인연속순매매상위"""


class TopForeignInstitutionTradesItem(TypedDict, total=False):
    """ka90009 외국인기관매매상위요청 — ``frgnr_orgn_trde_upper`` 목록의 한 줄."""

    for_netslmt_stk_cd: str
    """외인순매도종목코드"""
    for_netslmt_stk_nm: str
    """외인순매도종목명"""
    for_netslmt_amt: str
    """외인순매도금액 — 단위: 천만, 부호가 포함된 숫자"""
    for_netslmt_qty: str
    """외인순매도수량 — 단위: 1000주(천주), 부호가 포함된 숫자"""
    for_netprps_stk_cd: str
    """외인순매수종목코드"""
    for_netprps_stk_nm: str
    """외인순매수종목명"""
    for_netprps_amt: str
    """외인순매수금액 — 단위: 천만, 부호가 포함된 숫자"""
    for_netprps_qty: str
    """외인순매수수량 — 단위: 1000주(천주), 부호가 포함된 숫자"""
    orgn_netslmt_stk_cd: str
    """기관순매도종목코드"""
    orgn_netslmt_stk_nm: str
    """기관순매도종목명"""
    orgn_netslmt_amt: str
    """기관순매도금액 — 단위: 천만, 부호가 포함된 숫자"""
    orgn_netslmt_qty: str
    """기관순매도수량 — 단위: 1000주(천주), 부호가 포함된 숫자"""
    orgn_netprps_stk_cd: str
    """기관순매수종목코드"""
    orgn_netprps_stk_nm: str
    """기관순매수종목명"""
    orgn_netprps_amt: str
    """기관순매수금액 — 단위: 천만, 부호가 포함된 숫자"""
    orgn_netprps_qty: str
    """기관순매수수량 — 단위: 1000주(천주), 부호가 포함된 숫자"""


class TopForeignInstitutionTradesResponse(KiwoomResponse, total=False):
    """ka90009 외국인기관매매상위요청 — ``api.ranking.top_foreign_institution_trades()`` 응답."""

    frgnr_orgn_trde_upper: list[TopForeignInstitutionTradesItem]
    """외국인기관매매상위"""


class TopForeignLimitIncreaseItem(TypedDict, total=False):
    """ka10036 외인한도소진율증가상위 — ``for_limit_exh_rt_incrs_upper`` 목록의 한 줄."""

    rank: str
    """순위"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    poss_stkcnt: str
    """보유주식수 — 단위: 1주"""
    gain_pos_stkcnt: str
    """취득가능주식수 — 단위: 1주"""
    base_limit_exh_rt: str
    """기준한도소진율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    limit_exh_rt: str
    """한도소진율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    exh_rt_incrs: str
    """소진율증가 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class TopForeignLimitIncreaseResponse(KiwoomResponse, total=False):
    """ka10036 외인한도소진율증가상위 — ``api.ranking.top_foreign_limit_increase()`` 응답."""

    for_limit_exh_rt_incrs_upper: list[TopForeignLimitIncreaseItem]
    """외인한도소진율증가상위"""


class TopForeignTradesByPeriodItem(TypedDict, total=False):
    """ka10034 외인기간별매매상위요청 — ``for_dt_trde_upper`` 목록의 한 줄."""

    rank: str
    """순위"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    sel_bid: str
    """매도호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_bid: str
    """매수호가 — 단위: 원, 부호가 포함된 숫자"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    netprps_qty: str
    """순매수량 — 단위: 1주, 부호가 포함된 숫자"""
    gain_pos_stkcnt: str
    """취득가능주식수 — 단위: 1주"""


class TopForeignTradesByPeriodResponse(KiwoomResponse, total=False):
    """ka10034 외인기간별매매상위요청 — ``api.ranking.top_foreign_trades_by_period()`` 응답."""

    for_dt_trde_upper: list[TopForeignTradesByPeriodItem]
    """외인기간별매매상위"""


class TopIntradayInvestorTradingItem(TypedDict, total=False):
    """ka10065 장중투자자별매매상위요청 — ``opmr_invsr_trde_upper`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    sel_qty: str
    """매도금액/매도량 — 단위: 1주 혹은 백만원(amt_qty_tp파라미터로 설정), 부호가 있는 숫자"""
    buy_qty: str
    """매수금액/매수량 — 단위: 1주 혹은 백만원(amt_qty_tp파라미터로 설정), 부호가 있는 숫자"""
    netslmt: str
    """순매수/순매도 — 단위: 1주 혹은 백만원(trde_tp파라미터로 설정), 부호가 있는 숫자"""


class TopIntradayInvestorTradingResponse(KiwoomResponse, total=False):
    """ka10065 장중투자자별매매상위요청 — ``api.ranking.top_intraday_investor_trading()`` 응답."""

    opmr_invsr_trde_upper: list[TopIntradayInvestorTradingItem]
    """장중투자자별매매상위"""


class TopNetBuyingBrokersItem(TypedDict, total=False):
    """ka10042 순매수거래원순위요청 — ``netprps_trde_ori_rank`` 목록의 한 줄."""

    rank: str
    """순위"""
    mmcm_cd: str
    """회원사코드"""
    mmcm_nm: str
    """회원사명"""


class TopNetBuyingBrokersResponse(KiwoomResponse, total=False):
    """ka10042 순매수거래원순위요청 — ``api.ranking.top_net_buying_brokers()`` 응답."""

    netprps_trde_ori_rank: list[TopNetBuyingBrokersItem]
    """순매수거래원순위"""


class TopOrderBookVolumeItem(TypedDict, total=False):
    """ka10020 호가잔량상위요청 — ``bid_req_upper`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    tot_sel_req: str
    """총매도잔량 — 단위: 1주"""
    tot_buy_req: str
    """총매수잔량 — 단위: 1주"""
    netprps_req: str
    """순매수잔량 — 단위: 1주"""
    buy_rt: str
    """매수비율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""


class TopOrderBookVolumeResponse(KiwoomResponse, total=False):
    """ka10020 호가잔량상위요청 — ``api.ranking.top_order_book_volume()`` 응답."""

    bid_req_upper: list[TopOrderBookVolumeItem]
    """호가잔량상위"""


class TopTradingValueItem(TypedDict, total=False):
    """ka10032 거래대금상위요청 — ``trde_prica_upper`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    now_rank: str
    """현재순위"""
    pred_rank: str
    """전일순위"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_bid: str
    """매도호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_bid: str
    """매수호가 — 단위: 원, 부호가 포함된 숫자"""
    now_trde_qty: str
    """현재거래량 — 단위: 1주"""
    pred_trde_qty: str
    """전일거래량 — 단위: 1주"""
    trde_prica: str
    """거래대금 — 단위: 백만원"""


class TopTradingValueResponse(KiwoomResponse, total=False):
    """ka10032 거래대금상위요청 — ``api.ranking.top_trading_value()`` 응답."""

    trde_prica_upper: list[TopTradingValueItem]
    """거래대금상위"""


class TopVolumeTodayItem(TypedDict, total=False):
    """ka10030 당일거래량상위요청 — ``tdy_trde_qty_upper`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    pred_rt: str
    """전일비 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_tern_rt: str
    """거래회전율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_amt: str
    """거래금액 — 단위: 백만원"""
    opmr_trde_qty: str
    """장중거래량"""
    opmr_pred_rt: str
    """장중전일비"""
    opmr_trde_rt: str
    """장중거래회전율"""
    opmr_trde_amt: str
    """장중거래금액"""
    af_mkrt_trde_qty: str
    """장후거래량"""
    af_mkrt_pred_rt: str
    """장후전일비"""
    af_mkrt_trde_rt: str
    """장후거래회전율"""
    af_mkrt_trde_amt: str
    """장후거래금액"""
    bf_mkrt_trde_qty: str
    """장전거래량"""
    bf_mkrt_pred_rt: str
    """장전전일비"""
    bf_mkrt_trde_rt: str
    """장전거래회전율"""
    bf_mkrt_trde_amt: str
    """장전거래금액"""


class TopVolumeTodayResponse(KiwoomResponse, total=False):
    """ka10030 당일거래량상위요청 — ``api.ranking.top_volume_today()`` 응답."""

    tdy_trde_qty_upper: list[TopVolumeTodayItem]
    """당일거래량상위"""


class TopVolumeYesterdayItem(TypedDict, total=False):
    """ka10031 전일거래량상위요청 — ``pred_trde_qty_upper`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    trde_qty: str
    """거래량 — 단위: 1주"""


class TopVolumeYesterdayResponse(KiwoomResponse, total=False):
    """ka10031 전일거래량상위요청 — ``api.ranking.top_volume_yesterday()`` 응답."""

    pred_trde_qty_upper: list[TopVolumeYesterdayItem]
    """전일거래량상위"""


class AllIndustryIndexItem(TypedDict, total=False):
    """ka20003 전업종지수요청 — ``all_inds_idex`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 지수, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 지수, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1000주"""
    wght: str
    """비중 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_prica: str
    """거래대금 — 단위: 백만원"""
    upl: str
    """상한 — 단위: 종목수"""
    rising: str
    """상승 — 단위: 종목수"""
    stdns: str
    """보합 — 단위: 종목수"""
    fall: str
    """하락 — 단위: 종목수"""
    lst: str
    """하한 — 단위: 종목수"""
    flo_stk_num: str
    """상장종목수 — 단위: 종목수"""


class AllIndustryIndexResponse(KiwoomResponse, total=False):
    """ka20003 전업종지수요청 — ``api.sector.all_industry_index()`` 응답."""

    all_inds_idex: list[AllIndustryIndexItem]
    """전업종지수"""


class IndustryCurrentPriceItem(TypedDict, total=False):
    """ka20001 업종현재가요청 — ``inds_cur_prc_tm`` 목록의 한 줄."""

    tm_n: str
    """시간n — HHmmss"""
    cur_prc_n: str
    """현재가n — 단위: 지수, 부호가 포함된 숫자"""
    pred_pre_sig_n: str
    """전일대비기호n — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre_n: str
    """전일대비n — 단위: 지수, 부호가 포함된 숫자"""
    flu_rt_n: str
    """등락률n — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty_n: str
    """거래량n — 단위: 1000주"""
    acc_trde_qty_n: str
    """누적거래량n — 단위: 1000주"""


_IndustryCurrentPriceResponseKeys = TypedDict(
    "_IndustryCurrentPriceResponseKeys",
    {
        # 52주최고가 — 단위: 지수, 부호가 포함된 숫자
        "52wk_hgst_pric": str,
        # 52주최고가일 — YYYYMMDD
        "52wk_hgst_pric_dt": str,
        # 52주최고가대비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율
        "52wk_hgst_pric_pre_rt": str,
        # 52주최저가 — 단위: 지수, 부호가 포함된 숫자
        "52wk_lwst_pric": str,
        # 52주최저가일 — YYYYMMDD
        "52wk_lwst_pric_dt": str,
        # 52주최저가대비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율
        "52wk_lwst_pric_pre_rt": str,
    },
    total=False,
)


class IndustryCurrentPriceResponse(KiwoomResponse, _IndustryCurrentPriceResponseKeys, total=False):
    """ka20001 업종현재가요청 — ``api.sector.industry_current_price()`` 응답."""

    cur_prc: str
    """현재가 — 단위: 지수, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 지수, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1000주"""
    trde_prica: str
    """거래대금 — 단위: 백만원"""
    trde_frmatn_stk_num: str
    """거래형성종목수 — 단위: 종목수"""
    trde_frmatn_rt: str
    """거래형성비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    open_pric: str
    """시가 — 단위: 지수, 부호가 포함된 숫자"""
    high_pric: str
    """고가 — 단위: 지수, 부호가 포함된 숫자"""
    low_pric: str
    """저가 — 단위: 지수, 부호가 포함된 숫자"""
    upl: str
    """상한 — 단위: 종목수"""
    rising: str
    """상승 — 단위: 종목수"""
    stdns: str
    """보합 — 단위: 종목수"""
    fall: str
    """하락 — 단위: 종목수"""
    lst: str
    """하한 — 단위: 종목수"""
    inds_cur_prc_tm: list[IndustryCurrentPriceItem]
    """업종현재가_시간별"""


class IndustryDailyPriceItem(TypedDict, total=False):
    """ka20009 업종현재가일별요청 — ``inds_cur_prc_daly_rept`` 목록의 한 줄."""

    dt_n: str
    """일자n — YYYYMMDD"""
    cur_prc_n: str
    """현재가n — 단위: 지수, 부호가 포함된 숫자"""
    pred_pre_sig_n: str
    """전일대비기호n — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre_n: str
    """전일대비n — 단위: 지수, 부호가 포함된 숫자"""
    flu_rt_n: str
    """등락률n — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty_n: str
    """누적거래량n — 단위: 1000주"""


_IndustryDailyPriceResponseKeys = TypedDict(
    "_IndustryDailyPriceResponseKeys",
    {
        # 52주최고가 — 단위: 지수, 부호가 포함된 숫자
        "52wk_hgst_pric": str,
        # 52주최고가일 — YYYYMMDD
        "52wk_hgst_pric_dt": str,
        # 52주최고가대비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율
        "52wk_hgst_pric_pre_rt": str,
        # 52주최저가 — 단위: 지수, 부호가 포함된 숫자
        "52wk_lwst_pric": str,
        # 52주최저가일 — YYYYMMDD
        "52wk_lwst_pric_dt": str,
        # 52주최저가대비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율
        "52wk_lwst_pric_pre_rt": str,
    },
    total=False,
)


class IndustryDailyPriceResponse(KiwoomResponse, _IndustryDailyPriceResponseKeys, total=False):
    """ka20009 업종현재가일별요청 — ``api.sector.industry_daily_price()`` 응답."""

    cur_prc: str
    """현재가 — 단위: 지수, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 지수, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1000주"""
    trde_prica: str
    """거래대금 — 단위: 백만원"""
    trde_frmatn_stk_num: str
    """거래형성종목수 — 단위: 종목수"""
    trde_frmatn_rt: str
    """거래형성비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    open_pric: str
    """시가 — 단위: 지수, 부호가 포함된 숫자"""
    high_pric: str
    """고가 — 단위: 지수, 부호가 포함된 숫자"""
    low_pric: str
    """저가 — 단위: 지수, 부호가 포함된 숫자"""
    upl: str
    """상한 — 단위: 종목수"""
    rising: str
    """상승 — 단위: 종목수"""
    stdns: str
    """보합 — 단위: 종목수"""
    fall: str
    """하락 — 단위: 종목수"""
    lst: str
    """하한 — 단위: 종목수"""
    inds_cur_prc_daly_rept: list[IndustryDailyPriceItem]
    """업종현재가_일별반복"""


class IndustryInvestorNetBuyItem(TypedDict, total=False):
    """ka10051 업종별투자자순매수요청 — ``inds_netprps`` 목록의 한 줄."""

    inds_cd: str
    """업종코드"""
    inds_nm: str
    """업종명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_smbol: str
    """대비부호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    sc_netprps: str
    """증권순매수 — 단위: 억원 혹은 1000주, 부호가 포함된 숫자"""
    insrnc_netprps: str
    """보험순매수 — 단위: 억원 혹은 1000주, 부호가 포함된 숫자"""
    invtrt_netprps: str
    """투신순매수 — 단위: 억원 혹은 1000주, 부호가 포함된 숫자"""
    bank_netprps: str
    """은행순매수 — 단위: 억원 혹은 1000주, 부호가 포함된 숫자"""
    jnsinkm_netprps: str
    """종신금순매수 — 단위: 억원 혹은 1000주, 부호가 포함된 숫자"""
    endw_netprps: str
    """기금순매수 — 단위: 억원 혹은 1000주, 부호가 포함된 숫자"""
    etc_corp_netprps: str
    """기타법인순매수 — 단위: 억원 혹은 1000주, 부호가 포함된 숫자"""
    ind_netprps: str
    """개인순매수 — 단위: 억원 혹은 1000주, 부호가 포함된 숫자"""
    frgnr_netprps: str
    """외국인순매수 — 단위: 억원 혹은 1000주, 부호가 포함된 숫자"""
    native_trmt_frgnr_netprps: str
    """내국인대우외국인순매수 — 단위: 억원 혹은 1000주, 부호가 포함된 숫자"""
    natn_netprps: str
    """국가순매수 — 단위: 억원 혹은 1000주, 부호가 포함된 숫자"""
    samo_fund_netprps: str
    """사모펀드순매수 — 단위: 억원 혹은 1000주, 부호가 포함된 숫자"""
    orgn_netprps: str
    """기관계순매수 — 단위: 억원 혹은 1000주, 부호가 포함된 숫자"""


class IndustryInvestorNetBuyResponse(KiwoomResponse, total=False):
    """ka10051 업종별투자자순매수요청 — ``api.sector.industry_investor_net_buy()`` 응답."""

    inds_netprps: list[IndustryInvestorNetBuyItem]
    """업종별순매수"""


class IndustryProgramTradingResponse(KiwoomResponse, total=False):
    """ka10010 업종프로그램요청 — ``api.sector.industry_program_trading()`` 응답."""

    dfrt_trst_sell_qty: str
    """차익위탁매도수량"""
    dfrt_trst_sell_amt: str
    """차익위탁매도금액"""
    dfrt_trst_buy_qty: str
    """차익위탁매수수량"""
    dfrt_trst_buy_amt: str
    """차익위탁매수금액"""
    dfrt_trst_netprps_qty: str
    """차익위탁순매수수량"""
    dfrt_trst_netprps_amt: str
    """차익위탁순매수금액"""
    ndiffpro_trst_sell_qty: str
    """비차익위탁매도수량"""
    ndiffpro_trst_sell_amt: str
    """비차익위탁매도금액"""
    ndiffpro_trst_buy_qty: str
    """비차익위탁매수수량"""
    ndiffpro_trst_buy_amt: str
    """비차익위탁매수금액"""
    ndiffpro_trst_netprps_qty: str
    """비차익위탁순매수수량"""
    ndiffpro_trst_netprps_amt: str
    """비차익위탁순매수금액"""
    all_dfrt_trst_sell_qty: str
    """전체차익위탁매도수량"""
    all_dfrt_trst_sell_amt: str
    """전체차익위탁매도금액"""
    all_dfrt_trst_buy_qty: str
    """전체차익위탁매수수량"""
    all_dfrt_trst_buy_amt: str
    """전체차익위탁매수금액"""
    all_dfrt_trst_netprps_qty: str
    """전체차익위탁순매수수량"""
    all_dfrt_trst_netprps_amt: str
    """전체차익위탁순매수금액"""


class IndustryStockPriceItem(TypedDict, total=False):
    """ka20002 업종별주가요청 — ``inds_stkpc`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    now_trde_qty: str
    """현재거래량 — 단위: 1주"""
    sel_bid: str
    """매도호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_bid: str
    """매수호가 — 단위: 원, 부호가 포함된 숫자"""
    open_pric: str
    """시가 — 단위: 원, 부호가 포함된 숫자"""
    high_pric: str
    """고가 — 단위: 원, 부호가 포함된 숫자"""
    low_pric: str
    """저가 — 단위: 원, 부호가 포함된 숫자"""


class IndustryStockPriceResponse(KiwoomResponse, total=False):
    """ka20002 업종별주가요청 — ``api.sector.industry_stock_price()`` 응답."""

    inds_stkpc: list[IndustryStockPriceItem]
    """업종별주가"""


class ConsecutiveTradingStatusItem(TypedDict, total=False):
    """ka10131 기관외국인연속매매현황요청 — ``orgn_frgnr_cont_trde_prst`` 목록의 한 줄."""

    rank: str
    """순위"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    prid_stkpc_flu_rt: str
    """기간중주가등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    orgn_nettrde_amt: str
    """기관순매매금액 — 단위: 백만원, 부호가 포함된 숫자"""
    orgn_nettrde_qty: str
    """기관순매매량 — 단위: 1주, 부호가 포함된 숫자"""
    orgn_cont_netprps_dys: str
    """기관계연속순매수일수 — 부호가 포함된 숫자"""
    orgn_cont_netprps_qty: str
    """기관계연속순매수량 — 단위: 1주, 부호가 포함된 숫자"""
    orgn_cont_netprps_amt: str
    """기관계연속순매수금액 — 단위: 백만원, 부호가 포함된 숫자"""
    frgnr_nettrde_qty: str
    """외국인순매매량 — 단위: 1주, 부호가 포함된 숫자"""
    frgnr_nettrde_amt: str
    """외국인순매매액 — 단위: 백만원, 부호가 포함된 숫자"""
    frgnr_cont_netprps_dys: str
    """외국인연속순매수일수 — 부호가 포함된 숫자"""
    frgnr_cont_netprps_qty: str
    """외국인연속순매수량 — 단위: 1주, 부호가 포함된 숫자"""
    frgnr_cont_netprps_amt: str
    """외국인연속순매수금액 — 단위: 백만원, 부호가 포함된 숫자"""
    nettrde_qty: str
    """순매매량 — 단위: 1주, 부호가 포함된 숫자"""
    nettrde_amt: str
    """순매매액 — 단위: 백만원, 부호가 포함된 숫자"""
    tot_cont_netprps_dys: str
    """합계연속순매수일수 — 부호가 포함된 숫자"""
    tot_cont_nettrde_qty: str
    """합계연속순매매수량 — 단위: 1주, 부호가 포함된 숫자"""
    tot_cont_netprps_amt: str
    """합계연속순매수금액 — 단위: 백만원, 부호가 포함된 숫자"""


class ConsecutiveTradingStatusResponse(KiwoomResponse, total=False):
    """ka10131 기관외국인연속매매현황요청 — ``api.foreign_institution.consecutive_trading_status()``
    응답."""

    orgn_frgnr_cont_trde_prst: list[ConsecutiveTradingStatusItem]
    """기관외국인연속매매현황"""


class ForeignTradingTrendItem(TypedDict, total=False):
    """ka10008 주식외국인종목별매매동향 — ``stk_frgnr`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    close_pric: str
    """종가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    chg_qty: str
    """변동수량 — 단위: 1주, 부호가 포함된 숫자"""
    poss_stkcnt: str
    """보유주식수 — 단위: 1주"""
    wght: str
    """비중 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    gain_pos_stkcnt: str
    """취득가능주식수 — 단위: 1주"""
    frgnr_limit: str
    """외국인한도 — 단위: 1주"""
    frgnr_limit_irds: str
    """외국인한도증감"""
    limit_exh_rt: str
    """한도소진률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class ForeignTradingTrendResponse(KiwoomResponse, total=False):
    """ka10008 주식외국인종목별매매동향 — ``api.foreign_institution.foreign_trading_trend()``
    응답."""

    stk_frgnr: list[ForeignTradingTrendItem]
    """주식외국인"""


class GoldSpotInvestorStatusItem(TypedDict, total=False):
    """ka52301 금현물투자자현황 — ``inve_trad_stat`` 목록의 한 줄."""

    all_dfrt_trst_sell_qty: str
    """투자자별 매도 수량(천) — 단위: 1000주"""
    sell_qty_irds: str
    """투자자별 매도 수량 증감(천) — 단위: 1000주"""
    all_dfrt_trst_sell_amt: str
    """투자자별 매도 금액(억) — 단위: 억원"""
    sell_amt_irds: str
    """투자자별 매도 금액 증감(억) — 단위: 억원"""
    all_dfrt_trst_buy_qty: str
    """투자자별 매수 수량(천) — 단위: 1000주"""
    buy_qty_irds: str
    """투자자별 매수 수량 증감(천) — 단위: 1000주"""
    all_dfrt_trst_buy_amt: str
    """투자자별 매수 금액(억) — 단위: 억원"""
    buy_amt_irds: str
    """투자자별 매수 금액 증감(억) — 단위: 억원"""
    all_dfrt_trst_netprps_qty: str
    """투자자별 순매수 수량(천) — 단위: 1000주"""
    netprps_qty_irds: str
    """투자자별 순매수 수량 증감(천) — 단위: 1000주"""
    all_dfrt_trst_netprps_amt: str
    """투자자별 순매수 금액(억) — 단위: 억원"""
    netprps_amt_irds: str
    """투자자별 순매수 금액 증감(억) — 단위: 억원"""
    sell_uv: str
    """투자자별 매도 단가"""
    buy_uv: str
    """투자자별 매수 단가"""
    stk_nm: str
    """투자자 구분명"""
    acc_netprps_amt: str
    """누적 순매수 금액(억) — 단위: 억원"""
    acc_netprps_qty: str
    """누적 순매수 수량(천) — 단위: 1000주"""
    stk_cd: str
    """투자자 코드"""


class GoldSpotInvestorStatusResponse(KiwoomResponse, total=False):
    """ka52301 금현물투자자현황 — ``api.foreign_institution.gold_spot_investor_status()`` 응답."""

    inve_trad_stat: list[GoldSpotInvestorStatusItem]
    """금현물투자자현황"""


class InstitutionalStockResponse(KiwoomResponse, total=False):
    """ka10009 주식기관요청 — ``api.foreign_institution.institutional_stock()`` 응답."""


class ShortSellingTrendItem(TypedDict, total=False):
    """ka10014 공매도추이요청 — ``shrts_trnsn`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    close_pric: str
    """종가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    shrts_qty: str
    """공매도량 — 단위: 1주"""
    ovr_shrts_qty: str
    """누적공매도량 — 설정 기간의 공매도량 합산데이터"""
    trde_wght: str
    """매매비중 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    shrts_trde_prica: str
    """공매도거래대금 — 단위: 천원"""
    shrts_avg_pric: str
    """공매도평균가 — 단위: 원"""


class ShortSellingTrendResponse(KiwoomResponse, total=False):
    """ka10014 공매도추이요청 — ``api.short_selling.short_selling_trend()`` 응답."""

    shrts_trnsn: list[ShortSellingTrendItem]
    """공매도추이"""


class LendingDetailsItem(TypedDict, total=False):
    """ka90012 대차거래내역요청 — ``dbrt_trde_prps`` 목록의 한 줄."""

    stk_nm: str
    """종목명"""
    stk_cd: str
    """종목코드"""
    dbrt_trde_cntrcnt: str
    """대차거래체결주수 — 단위: 1주"""
    dbrt_trde_rpy: str
    """대차거래상환주수 — 단위: 1주"""
    rmnd: str
    """잔고주수 — 단위: 1주"""
    remn_amt: str
    """잔고금액 — 단위: 백만원"""


class LendingDetailsResponse(KiwoomResponse, total=False):
    """ka90012 대차거래내역요청 — ``api.slb.lending_details()`` 응답."""

    dbrt_trde_prps: list[LendingDetailsItem]
    """대차거래내역"""


class LendingTrendItem(TypedDict, total=False):
    """ka10068 대차거래추이요청 — ``dbrt_trde_trnsn`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    dbrt_trde_cntrcnt: str
    """대차거래체결주수 — 단위: 1주"""
    dbrt_trde_rpy: str
    """대차거래상환주수 — 단위: 1주"""
    dbrt_trde_irds: str
    """대차거래증감 — 단위: 1주"""
    rmnd: str
    """잔고주수 — 단위: 1주"""
    remn_amt: str
    """잔고금액 — 단위: 백만원"""


class LendingTrendResponse(KiwoomResponse, total=False):
    """ka10068 대차거래추이요청 — ``api.slb.lending_trend()`` 응답."""

    dbrt_trde_trnsn: list[LendingTrendItem]
    """대차거래추이"""


class LendingTrendByStockItem(TypedDict, total=False):
    """ka20068 대차거래추이요청(종목별) — ``dbrt_trde_trnsn`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    dbrt_trde_cntrcnt: str
    """대차거래체결주수 — 단위: 1주"""
    dbrt_trde_rpy: str
    """대차거래상환주수 — 단위: 1주"""
    dbrt_trde_irds: str
    """대차거래증감 — 단위: 1주"""
    rmnd: str
    """잔고주수 — 단위: 1주"""
    remn_amt: str
    """잔고금액 — 단위: 백만원"""


class LendingTrendByStockResponse(KiwoomResponse, total=False):
    """ka20068 대차거래추이요청(종목별) — ``api.slb.lending_trend_by_stock()`` 응답."""

    dbrt_trde_trnsn: list[LendingTrendByStockItem]
    """대차거래추이"""


class Top10LendingItem(TypedDict, total=False):
    """ka10069 대차거래상위10종목요청 — ``dbrt_trde_upper_10stk`` 목록의 한 줄."""

    stk_nm: str
    """종목명"""
    stk_cd: str
    """종목코드"""
    dbrt_trde_cntrcnt: str
    """대차거래체결주수 — 단위: 1주"""
    dbrt_trde_rpy: str
    """대차거래상환주수 — 단위: 1주"""
    rmnd: str
    """잔고주수 — 단위: 1주"""
    remn_amt: str
    """잔고금액 — 단위: 백만원"""


class Top10LendingResponse(KiwoomResponse, total=False):
    """ka10069 대차거래상위10종목요청 — ``api.slb.top10_lending()`` 응답."""

    dbrt_trde_cntrcnt_sum: str
    """대차거래체결주수합 — 단위: 1주"""
    dbrt_trde_rpy_sum: str
    """대차거래상환주수합 — 단위: 1주"""
    rmnd_sum: str
    """잔고주수합 — 단위: 1주"""
    remn_amt_sum: str
    """잔고금액합 — 단위: 백만원"""
    dbrt_trde_cntrcnt_rt: str
    """대차거래체결주수비율 — 소수점 제거 된 100배 값으로 제공 예) "2658"는 26.58%를 의미합니다."""
    dbrt_trde_rpy_rt: str
    """대차거래상환주수비율 — 소수점 제거 된 100배 값으로 제공 예) "2658"는 26.58%를 의미합니다."""
    rmnd_rt: str
    """잔고주수비율 — 소수점 제거 된 100배 값으로 제공 예) "2658"는 26.58%를 의미합니다."""
    remn_amt_rt: str
    """잔고금액비율 — 소수점 제거 된 100배 값으로 제공 예) "2658"는 26.58%를 의미합니다."""
    dbrt_trde_upper_10stk: list[Top10LendingItem]
    """대차거래상위10종목"""


class ThemeComponentStocksItem(TypedDict, total=False):
    """ka90002 테마구성종목요청 — ``thema_comp_stk`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    flu_sig: str
    """등락기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    sel_bid: str
    """매도호가 — 단위: 원, 부호가 포함된 숫자"""
    sel_req: str
    """매도잔량 — 단위: 1주"""
    buy_bid: str
    """매수호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_req: str
    """매수잔량 — 단위: 1주"""
    dt_prft_rt_n: str
    """기간수익률n — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class ThemeComponentStocksResponse(KiwoomResponse, total=False):
    """ka90002 테마구성종목요청 — ``api.theme.theme_component_stocks()`` 응답."""

    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    dt_prft_rt: str
    """기간수익률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    thema_comp_stk: list[ThemeComponentStocksItem]
    """테마구성종목"""


class ThemeGroupListItem(TypedDict, total=False):
    """ka90001 테마그룹별요청 — ``thema_grp`` 목록의 한 줄."""

    thema_grp_cd: str
    """테마그룹코드"""
    thema_nm: str
    """테마명"""
    stk_num: str
    """종목수"""
    flu_sig: str
    """등락기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    rising_stk_num: str
    """상승종목수"""
    fall_stk_num: str
    """하락종목수"""
    dt_prft_rt: str
    """기간수익률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    main_stk: str
    """주요종목"""


class ThemeGroupListResponse(KiwoomResponse, total=False):
    """ka90001 테마그룹별요청 — ``api.theme.theme_group_list()`` 응답."""

    thema_grp: list[ThemeGroupListItem]
    """테마그룹별"""


class ChangeRateRankingItem(TypedDict, total=False):
    """ka30009 ELW등락율순위요청 — ``elwflu_rt_rank`` 목록의 한 줄."""

    rank: str
    """순위"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_req: str
    """매도잔량 — 단위: 1주"""
    buy_req: str
    """매수잔량 — 단위: 1주"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    trde_prica: str
    """거래대금 — 단위: 백만원"""


class ChangeRateRankingResponse(KiwoomResponse, total=False):
    """ka30009 ELW등락율순위요청 — ``api.elw.change_rate_ranking()`` 응답."""

    elwflu_rt_rank: list[ChangeRateRankingItem]
    """ELW등락율순위"""


class ConditionSearchItem(TypedDict, total=False):
    """ka30005 ELW조건검색요청 — ``elwcnd_qry`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    isscomp_nm: str
    """발행사명"""
    sqnc: str
    """회차"""
    base_aset_nm: str
    """기초자산명"""
    rght_tp: str
    """권리구분"""
    expr_dt: str
    """만기일 — YYYYMMDD"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_tp: str
    """대비구분 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    trde_qty_pre: str
    """거래량대비 — 단위: 1주, 부호가 포함된 숫자"""
    trde_prica: str
    """거래대금 — 단위: 백만원"""
    pred_trde_qty: str
    """전일거래량 — 단위: 1주"""
    sel_bid: str
    """매도호가 — 단위: 원, 부호가 포함된 숫자"""
    buy_bid: str
    """매수호가 — 단위: 원, 부호가 포함된 숫자"""
    prty: str
    """패리티 — 소수점 둘째 자리까지 포맷된 숫자"""
    gear_rt: str
    """기어링비율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    pl_qutr_rt: str
    """손익분기율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    cfp: str
    """자본지지점"""
    theory_pric: str
    """이론가"""
    innr_vltl: str
    """내재변동성"""
    delta: str
    """델타"""
    lvrg: str
    """레버리지"""
    exec_pric: str
    """행사가격 — 단위: 원"""
    cnvt_rt: str
    """전환비율 — 소수점 넷째 자리까지 포맷된 숫자"""
    lpposs_rt: str
    """LP보유비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    pl_qutr_pt: str
    """손익분기점"""
    fin_trde_dt: str
    """최종거래일 — YYYYMMDD"""
    flo_dt: str
    """상장일 — YYYYMMDD"""
    lpinitlast_suply_dt: str
    """LP초종공급일 — YYYYMMDD"""
    stk_nm: str
    """종목명"""
    srvive_dys: str
    """잔존일수"""
    dispty_rt: str
    """괴리율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    lpmmcm_nm: str
    """LP회원사명"""
    lpmmcm_nm_1: str
    """LP회원사명1"""
    lpmmcm_nm_2: str
    """LP회원사명2"""
    xraymont_cntr_qty_arng_trde_tp: str
    """Xray순간체결량정리매매구분"""
    xraymont_cntr_qty_profa_100tp: str
    """Xray순간체결량증거금100구분"""


class ConditionSearchResponse(KiwoomResponse, total=False):
    """ka30005 ELW조건검색요청 — ``api.elw.condition_search()`` 응답."""

    elwcnd_qry: list[ConditionSearchItem]
    """ELW조건검색"""


class DailySensitivityIndicatorItem(TypedDict, total=False):
    """ka10048 ELW일별민감도지표요청 — ``elwdaly_snst_ix`` 목록의 한 줄."""

    dt: str
    """일자"""
    iv: str
    """IV — 소수점 제거 된 100배 값으로 제공 예) "2658"는 26.58를 의미합니다."""
    delta: str
    """델타 — 소수점 제거한 값으로 제공 예) "590470"값은 0.590470을 의미합니다."""
    gam: str
    """감마 — 소수점 제거한 값으로 제공 예) "167"값은 0.000167을 의미합니다."""
    theta: str
    """쎄타 — 소수점 제거한 값으로 제공 예) "-991554"값은 -0.991554를 의미합니다."""
    vega: str
    """베가 — 소수점 제거한 값으로 제공 예) "-991554"값은 -0.991554를 의미합니다."""
    law: str
    """로 — 소수점 제거한 값으로 제공 예) "76850"값은 0.076850을 의미합니다."""
    lp: str
    """LP — 소수점 제거 된 100배 값으로 제공 예) "6197"값은 61.87을 의미합니다."""


class DailySensitivityIndicatorResponse(KiwoomResponse, total=False):
    """ka10048 ELW일별민감도지표요청 — ``api.elw.daily_sensitivity_indicator()`` 응답."""

    elwdaly_snst_ix: list[DailySensitivityIndicatorItem]
    """ELW일별민감도지표"""


class DetailedStockInfoResponse(KiwoomResponse, total=False):
    """ka30012 ELW종목상세정보요청 — ``api.elw.detailed_stock_info()`` 응답."""

    aset_cd: str
    """자산코드"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    lpmmcm_nm: str
    """LP회원사명"""
    lpmmcm_nm_1: str
    """LP회원사명1"""
    lpmmcm_nm_2: str
    """LP회원사명2"""
    elwrght_cntn: str
    """ELW권리내용"""
    elwexpr_evlt_pric: str
    """ELW만기평가가격"""
    elwtheory_pric: str
    """ELW이론가 — 소수점 제거 된 100배 값으로 제공 예) "4234322"값은 42,344.22를 의미합니다."""
    dispty_rt: str
    """괴리율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    elwinnr_vltl: str
    """ELW내재변동성"""
    exp_rght_pric: str
    """예상권리가"""
    elwpl_qutr_rt: str
    """ELW손익분기율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    elwexec_pric: str
    """ELW행사가"""
    elwcnvt_rt: str
    """ELW전환비율 — 소수점 넷째 자리까지 포맷된 숫자"""
    elwcmpn_rt: str
    """ELW보상율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    elwpric_rising_part_rt: str
    """ELW가격상승참여율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    elwrght_type: str
    """ELW권리유형"""
    elwsrvive_dys: str
    """ELW잔존일수"""
    stkcnt: str
    """상장주식수 — 단위: 천원"""
    elwlpord_pos: str
    """ELWLP주문가능"""
    lpposs_rt: str
    """LP보유비율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    lprmnd_qty: str
    """LP보유수량 — 단위: 1주"""
    elwspread: str
    """ELW스프레드 — 소수점 둘째 자리까지 포맷된 숫자"""
    elwprty: str
    """ELW패리티 — 소수점 둘째 자리까지 포맷된 숫자"""
    elwgear: str
    """ELW기어링 — 소수점 둘째 자리까지 포맷된 숫자"""
    elwflo_dt: str
    """ELW상장일 — YYYYMMDD"""
    elwfin_trde_dt: str
    """ELW최종거래일 — YYYYMMDD"""
    expr_dt: str
    """만기일 — YYYYMMDD"""
    exec_dt: str
    """행사일 — YYYYMMDD"""
    lpsuply_end_dt: str
    """LP공급종료일 — YYYYMMDD"""
    elwpay_dt: str
    """ELW지급일 — YYYYMMDD"""
    elwinvt_ix_comput: str
    """ELW투자지표산출"""
    elwpay_agnt: str
    """ELW지급대리인"""
    elwappr_way: str
    """ELW결재방법"""
    elwrght_exec_way: str
    """ELW권리행사방식"""
    elwpblicte_orgn: str
    """ELW발행기관"""
    dcsn_pay_amt: str
    """확정지급액 — 소수점 셋째 자리까지 포맷된 숫자"""
    kobarr: str
    """KO베리어"""
    iv: str
    """IV — 소수점 셋째 자리까지 포맷된 숫자"""
    clsprd_end_elwocr: str
    """종기종료ELW발생"""
    bsis_aset_1: str
    """기초자산1"""
    bsis_aset_comp_rt_1: str
    """기초자산구성비율1 — 소수점 셋째 자리까지 포맷된 숫자"""
    bsis_aset_2: str
    """기초자산2"""
    bsis_aset_comp_rt_2: str
    """기초자산구성비율2 — 소수점 셋째 자리까지 포맷된 숫자"""
    bsis_aset_3: str
    """기초자산3"""
    bsis_aset_comp_rt_3: str
    """기초자산구성비율3 — 소수점 셋째 자리까지 포맷된 숫자"""
    bsis_aset_4: str
    """기초자산4"""
    bsis_aset_comp_rt_4: str
    """기초자산구성비율4 — 소수점 셋째 자리까지 포맷된 숫자"""
    bsis_aset_5: str
    """기초자산5"""
    bsis_aset_comp_rt_5: str
    """기초자산구성비율5 — 소수점 셋째 자리까지 포맷된 숫자"""
    fr_dt: str
    """평가시작일자"""
    to_dt: str
    """평가종료일자"""
    fr_tm: str
    """평가시작시간"""
    evlt_end_tm: str
    """평가종료시간"""
    evlt_pric: str
    """평가가격"""
    evlt_fnsh_yn: str
    """평가완료여부"""
    all_hgst_pric: str
    """전체최고가"""
    all_lwst_pric: str
    """전체최저가"""
    imaf_hgst_pric: str
    """직후최고가"""
    imaf_lwst_pric: str
    """직후최저가"""
    sndhalf_mrkt_hgst_pric: str
    """후반장최고가"""
    sndhalf_mrkt_lwst_pric: str
    """후반장최저가"""


class LpDailyHoldingTrendItem(TypedDict, total=False):
    """ka30003 ELWLP보유일별추이요청 — ``elwlpposs_daly_trnsn`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_tp: str
    """대비구분"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    trde_prica: str
    """거래대금 — 단위: 백만원"""
    chg_qty: str
    """변동수량 — 단위: 1주"""
    lprmnd_qty: str
    """LP보유수량 — 단위: 1주"""
    wght: str
    """비중 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class LpDailyHoldingTrendResponse(KiwoomResponse, total=False):
    """ka30003 ELWLP보유일별추이요청 — ``api.elw.lp_daily_holding_trend()`` 응답."""

    elwlpposs_daly_trnsn: list[LpDailyHoldingTrendItem]
    """ELWLP보유일별추이"""


class OrderVolumeRankingItem(TypedDict, total=False):
    """ka30010 ELW잔량순위요청 — ``elwreq_rank`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    rank: str
    """순위"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    sel_req: str
    """매도잔량 — 단위: 1주"""
    buy_req: str
    """매수잔량 — 단위: 1주"""
    netprps_req: str
    """순매수잔량 — 단위: 1주"""
    trde_prica: str
    """거래대금 — 단위: 백만원"""


class OrderVolumeRankingResponse(KiwoomResponse, total=False):
    """ka30010 ELW잔량순위요청 — ``api.elw.order_volume_ranking()`` 응답."""

    elwreq_rank: list[OrderVolumeRankingItem]
    """ELW잔량순위"""


class PremiumRateItem(TypedDict, total=False):
    """ka30004 ELW괴리율요청 — ``elwdispty_rt`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    isscomp_nm: str
    """발행사명"""
    sqnc: str
    """회차"""
    base_aset_nm: str
    """기초자산명"""
    rght_tp: str
    """권리구분"""
    dispty_rt: str
    """괴리율 — 소수점 제거 된 100배 값으로 제공 예) "2658"값은 26.58을 의미합니다."""
    basis: str
    """베이시스 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    srvive_dys: str
    """잔존일수"""
    theory_pric: str
    """이론가 — 소수점 제거 된 100배 값으로 제공 예) "2658"값은 26.58을 의미합니다."""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_tp: str
    """대비구분 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    stk_nm: str
    """종목명"""


class PremiumRateResponse(KiwoomResponse, total=False):
    """ka30004 ELW괴리율요청 — ``api.elw.premium_rate()`` 응답."""

    elwdispty_rt: list[PremiumRateItem]
    """ELW괴리율"""


class PriceSpikeItem(TypedDict, total=False):
    """ka30001 ELW가격급등락요청 — ``elwpric_jmpflu`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    rank: str
    """순위"""
    stk_nm: str
    """종목명"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    trde_end_elwbase_pric: str
    """거래종료ELW기준가 — 단위: 원"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    base_pre: str
    """기준대비 — 단위: 원"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    jmp_rt: str
    """급등율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class PriceSpikeResponse(KiwoomResponse, total=False):
    """ka30001 ELW가격급등락요청 — ``api.elw.price_spike()`` 응답."""

    base_pric_tm: str
    """기준가시간"""
    elwpric_jmpflu: list[PriceSpikeItem]
    """ELW가격급등락"""


class ProximityRateItem(TypedDict, total=False):
    """ka30011 ELW근접율요청 — ``elwalacc_rt`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    alacc_rt: str
    """근접율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""


class ProximityRateResponse(KiwoomResponse, total=False):
    """ka30011 ELW근접율요청 — ``api.elw.proximity_rate()`` 응답."""

    elwalacc_rt: list[ProximityRateItem]
    """ELW근접율"""


class SensitivityIndicatorItem(TypedDict, total=False):
    """ka10050 ELW민감도지표요청 — ``elwsnst_ix_array`` 목록의 한 줄."""

    cntr_tm: str
    """체결시간 — HHmmss"""
    cur_prc: str
    """현재가 — 단위: 원"""
    elwtheory_pric: str
    """ELW이론가 — 소수점 제거 된 100배 값으로 제공 예) "2658"값은 26.58을 의미합니다."""
    iv: str
    """IV — 소수점 제거 된 100배 값으로 제공 예) "2658"값은 26.58을 의미합니다."""
    delta: str
    """델타 — 소수점 제거한 값으로 제공 예) "590470"값은 0.590470을 의미합니다."""
    gam: str
    """감마 — 소수점 제거한 값으로 제공 예) "163"값은 0.000163을 의미합니다."""
    theta: str
    """쎄타 — 소수점 제거한 값으로 제공 예) "-1057402"값은 -1.057402을 의미합니다."""
    vega: str
    """베가 — 소수점 제거한 값으로 제공 예) "290965"값은 0.290965을 의미합니다."""
    law: str
    """로 — 소수점 제거한 값으로 제공 예) "73629"값은 0.073629을 의미합니다."""
    lp: str
    """LP — 소수점 제거 된 100배 값으로 제공 예) "2658"값은 26.58을 의미합니다."""


class SensitivityIndicatorResponse(KiwoomResponse, total=False):
    """ka10050 ELW민감도지표요청 — ``api.elw.sensitivity_indicator()`` 응답."""

    elwsnst_ix_array: list[SensitivityIndicatorItem]
    """ELW민감도지표배열"""


class TopNetBuyingByBrokerItem(TypedDict, total=False):
    """ka30002 거래원별ELW순매매상위요청 — ``trde_ori_elwnettrde_upper`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stkpc_flu: str
    """주가등락 — 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    netprps: str
    """순매수 — 단위: 1주, 부호가 포함된 숫자"""
    buy_trde_qty: str
    """매수거래량 — 단위: 1주"""
    sel_trde_qty: str
    """매도거래량 — 단위: 1주"""


class TopNetBuyingByBrokerResponse(KiwoomResponse, total=False):
    """ka30002 거래원별ELW순매매상위요청 — ``api.elw.top_net_buying_by_broker()`` 응답."""

    trde_ori_elwnettrde_upper: list[TopNetBuyingByBrokerItem]
    """거래원별ELW순매매상위"""


class DailyExecutionItem(TypedDict, total=False):
    """ka40008 ETF일자별체결요청 — ``etfnetprps_qty_array`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    cur_prc_n: str
    """현재가n — 단위: 원, 부호가 포함된 숫자"""
    pre_sig_n: str
    """대비기호n — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre_n: str
    """전일대비n — 단위: 원, 부호가 포함된 숫자"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    for_netprps_qty: str
    """외인순매수수량 — 단위: 1주, 부호가 포함된 숫자"""
    orgn_netprps_qty: str
    """기관순매수수량 — 단위: 1주, 부호가 포함된 숫자"""


class DailyExecutionResponse(KiwoomResponse, total=False):
    """ka40008 ETF일자별체결요청 — ``api.etf.daily_execution()`` 응답."""

    cntr_tm: str
    """체결시간 — HHmmss"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    trde_qty: str
    """거래량 — 단위: 1주, 부호가 포함된 숫자"""
    etfnetprps_qty_array: list[DailyExecutionItem]
    """ETF순매수수량배열"""


class DailyTrendItem(TypedDict, total=False):
    """ka40003 ETF일별추이요청 — ``etfdaly_trnsn`` 목록의 한 줄."""

    cntr_dt: str
    """체결일자 — YYYYMMDD"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    pre_rt: str
    """대비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    nav: str
    """NAV — 부호 포함 소수점 둘째 자리까지 포맷된 숫자"""
    acc_trde_prica: str
    """누적거래대금 — 단위: 1주"""
    navidex_dispty_rt: str
    """NAV/지수괴리율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    navetfdispty_rt: str
    """NAV/ETF괴리율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trace_eor_rt: str
    """추적오차율 — 소수점 제거 된 100배 값으로 제공 예) "2658"값은 26.58을 의미합니다."""
    trace_cur_prc: str
    """추적현재가 — 소수점 제거 된 100배 값으로 제공 예) "2658"값은 26.58을 의미합니다."""
    trace_pred_pre: str
    """추적전일대비 — 소수점 제거 된 100배 값으로 제공 예) "2658"값은 26.58을 의미합니다."""
    trace_pre_sig: str
    """추적대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""


class DailyTrendResponse(KiwoomResponse, total=False):
    """ka40003 ETF일별추이요청 — ``api.etf.daily_trend()`` 응답."""

    etfdaly_trnsn: list[DailyTrendItem]
    """ETF일별추이"""


class OverallMarketPriceItem(TypedDict, total=False):
    """ka40004 ETF전체시세요청 — ``etfall_mrpr`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_cls: str
    """종목분류"""
    stk_nm: str
    """종목명"""
    close_pric: str
    """종가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    pre_rt: str
    """대비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    nav: str
    """NAV — 부호 포함 소수점 둘째 자리까지 포맷된 숫자"""
    trace_eor_rt: str
    """추적오차율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    txbs: str
    """과표기준"""
    dvid_bf_base: str
    """배당전기준"""
    pred_dvida: str
    """전일배당금"""
    trace_idex_nm: str
    """추적지수명"""
    drng: str
    """배수"""
    trace_idex_cd: str
    """추적지수코드"""
    trace_idex: str
    """추적지수"""
    trace_flu_rt: str
    """추적등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class OverallMarketPriceResponse(KiwoomResponse, total=False):
    """ka40004 ETF전체시세요청 — ``api.etf.overall_market_price()`` 응답."""

    etfall_mrpr: list[OverallMarketPriceItem]
    """ETF전체시세"""


class ReturnRateItem(TypedDict, total=False):
    """ka40001 ETF수익율요청 — ``etfprft_rt_lst`` 목록의 한 줄."""

    etfprft_rt: str
    """ETF수익률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    cntr_prft_rt: str
    """체결수익률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    for_netprps_qty: str
    """외인순매수수량"""
    orgn_netprps_qty: str
    """기관순매수수량"""


class ReturnRateResponse(KiwoomResponse, total=False):
    """ka40001 ETF수익율요청 — ``api.etf.return_rate()`` 응답."""

    etfprft_rt_lst: list[ReturnRateItem]
    """ETF수익율"""


class StockInfoResponse(KiwoomResponse, total=False):
    """ka40002 ETF종목정보요청 — ``api.etf.stock_info()`` 응답."""

    stk_nm: str
    """종목명"""
    etfobjt_idex_nm: str
    """ETF대상지수명"""
    wonju_pric: str
    """원주가격"""
    etftxon_type: str
    """ETF과세유형"""
    etntxon_type: str
    """ETN과세유형"""


class TimeNavItem(TypedDict, total=False):
    """ka40009 ETF시간대별NAV현황 — ``etfnavarray`` 목록의 한 줄."""

    nav: str
    """NAV"""
    navpred_pre: str
    """NAV전일대비"""
    navflu_rt: str
    """NAV등락율"""
    trace_eor_rt: str
    """추적오차율"""
    dispty_rt: str
    """괴리율"""
    stkcnt: str
    """주식수"""
    base_pric: str
    """기준가"""
    for_rmnd_qty: str
    """외인보유수량"""
    repl_pric: str
    """대용가"""
    conv_pric: str
    """환산가격"""
    drstk: str
    """DR/주"""
    wonju_pric: str
    """원주가격"""


class TimeNavResponse(KiwoomResponse, total=False):
    """ka40009 ETF시간대별NAV현황 — ``api.etf.time_nav()`` 응답."""

    etfnavarray: list[TimeNavItem]
    """ETFNAV배열"""


class TimeSegmentExecutionItem(TypedDict, total=False):
    """ka40007 ETF시간대별체결요청 — ``etftisl_cntr_array`` 목록의 한 줄."""

    cntr_tm: str
    """체결시간 — HHmmss"""
    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    trde_qty: str
    """거래량 — 단위: 1주, 부호가 포함된 숫자"""
    stex_tp: str
    """거래소구분 — KRX , NXT , 통합"""


class TimeSegmentExecutionResponse(KiwoomResponse, total=False):
    """ka40007 ETF시간대별체결요청 — ``api.etf.time_segment_execution()`` 응답."""

    stk_cls: str
    """종목분류"""
    stk_nm: str
    """종목명"""
    etfobjt_idex_nm: str
    """ETF대상지수명"""
    etfobjt_idex_cd: str
    """ETF대상지수코드"""
    objt_idex_pre_rt: str
    """대상지수대비율 — 소수점 둘째 자리까지 포맷된 숫자"""
    wonju_pric: str
    """원주가격"""
    etftisl_cntr_array: list[TimeSegmentExecutionItem]
    """ETF시간대별체결배열"""


class TimeSegmentTrendItem(TypedDict, total=False):
    """ka40006 ETF시간대별추이요청 — ``etftisl_trnsn`` 목록의 한 줄."""

    tm: str
    """시간 — HHmmss"""
    close_pric: str
    """종가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    flu_rt: str
    """등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    nav: str
    """NAV — 부호 포함 소수점 둘째 자리까지 포맷된 숫자"""
    trde_prica: str
    """거래대금 — 단위: 백만원"""
    navidex: str
    """NAV지수 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    navetf: str
    """괴리율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trace: str
    """추적오차율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trace_idex: str
    """추적지수 — 소수점 제거 된 100배 값으로 제공 예) "2658"값은 26.58을 의미합니다."""
    trace_idex_pred_pre: str
    """추적지수전일대비 — 소수점 제거 된 100배 값으로 제공 예) "2658"값은 26.58을 의미합니다."""
    trace_idex_pred_pre_sig: str
    """추적지수전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""


class TimeSegmentTrendResponse(KiwoomResponse, total=False):
    """ka40006 ETF시간대별추이요청 — ``api.etf.time_segment_trend()`` 응답."""

    stk_nm: str
    """종목명"""
    etfobjt_idex_nm: str
    """ETF대상지수명"""
    wonju_pric: str
    """원주가격"""
    etftxon_type: str
    """ETF과세유형"""
    etntxon_type: str
    """ETN과세유형"""
    etftisl_trnsn: list[TimeSegmentTrendItem]
    """ETF시간대별추이"""


class TimeTrendItem(TypedDict, total=False):
    """ka40010 ETF시간대별수급현황 — ``etftisl_trnsn`` 목록의 한 줄."""

    cur_prc: str
    """현재가 — 단위: 원, 부호가 포함된 숫자"""
    pre_sig: str
    """대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: 원, 부호가 포함된 숫자"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    for_netprps: str
    """외인순매수 — 단위: 1주, 부호가 포함된 숫자"""


class TimeTrendResponse(KiwoomResponse, total=False):
    """ka40010 ETF시간대별수급현황 — ``api.etf.time_trend()`` 응답."""

    etftisl_trnsn: list[TimeTrendItem]
    """ETF시간대별추이"""


class USDailyAccountReturnItem(TypedDict, total=False):
    """usa21670 미국주식 일별계좌수익률현황 — ``result_list`` 목록의 한 줄."""

    base_dt: str
    """기준일"""
    stk_evlta: str
    """주식평가금"""
    pl_amt: str
    """손익금액"""
    dvid_amt: str
    """배당금액"""
    cmsn_tax: str
    """수수료+세금"""
    acum_pl_amt: str
    """누적손익"""
    pymn_amt: str
    """출금금액"""
    dast: str
    """예탁자산"""
    dly_amt: str
    """연체금액"""
    sell_amt: str
    """매도금액"""
    buy_amt: str
    """매수금액"""
    prft_rt: str
    """수익률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    frgn_stk_outq_amt: str
    """출고금액"""
    frgn_stk_inq_amt: str
    """입고금액"""
    ina_amt: str
    """입금금액"""
    exrt: str
    """환율"""


class USDailyAccountReturnResponse(KiwoomResponse, total=False):
    """usa21670 미국주식 일별계좌수익률현황 — ``api.us.account.daily_account_return()`` 응답."""

    result_list: list[USDailyAccountReturnItem]
    """결과리스트"""


class USDailyOrderExecutionsItem(TypedDict, total=False):
    """ust21150 미국주식 일별 주문체결내역 — ``result_list`` 목록의 한 줄."""

    ord_no: str
    """주문번호"""
    crnc_code: str
    """통화코드"""
    stk_cd: str
    """종목코드"""
    isin_code: str
    """국제표준코드"""
    frgn_trde_tp: str
    """매매구분"""
    ord_qty: str
    """주문수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    cntr_qty: str
    """체결수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    mdfy_qty: str
    """정정수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    cncl_qty: str
    """취소수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    frgn_msg_code: str
    """해외메세지코드"""
    rsrv_tp: str
    """예약구분"""
    oppo_trde_tp_nm: str
    """반대매매구분명"""
    comm_ord_tp_nm: str
    """통신주문구분명"""
    ord_time: str
    """주문시간 — HH:mm:ss"""
    crnc_nm: str
    """통화코드명"""
    stex_nm: str
    """거래소코드명"""
    frgn_stk_nm: str
    """종목명"""
    slby_tp_nm: str
    """매도매수구분명"""
    ord_uv: str
    """주문단가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    stop_pric: str
    """STOP가격 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    cntr_uv: str
    """체결단가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    mdfy_uv: str
    """정정단가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    ord_remnq: str
    """주문잔량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    ord_stat_nm: str
    """주문상태명"""
    text1: str
    """거부사유"""
    inpt_chnl_tp: str
    """입력매체구분명"""
    ord_resp_time: str
    """주문응답수신시간 — HH:mm:ss"""
    cntr_time: str
    """체결시간"""


class USDailyOrderExecutionsResponse(KiwoomResponse, total=False):
    """ust21150 미국주식 일별 주문체결내역 — ``api.us.account.daily_order_executions()`` 응답."""

    result_list: list[USDailyOrderExecutionsItem]
    """결과리스트"""


class USDailyRealizedPnlItem(TypedDict, total=False):
    """ust21660 미국주식 일별 실현손익 — ``result_list`` 목록의 한 줄."""

    trde_dt: str
    """매매일자"""
    buy_amt: str
    """매수금액"""
    sell_amt: str
    """매도금액"""
    pl_amt: str
    """실현손익금액"""
    cmsn: str
    """수수료"""
    tax: str
    """세금"""


class USDailyRealizedPnlResponse(KiwoomResponse, total=False):
    """ust21660 미국주식 일별 실현손익 — ``api.us.account.daily_realized_pnl()`` 응답."""

    tot_buy_amt: str
    """총매수금액"""
    tot_sell_amt: str
    """총매도금액"""
    tot_pl_amt: str
    """총실현손익금액"""
    tot_cmsn: str
    """수수료합"""
    tot_tax: str
    """세금합"""
    result_list: list[USDailyRealizedPnlItem]
    """결과리스트"""


class USDailyRealizedPnlByStockItem(TypedDict, total=False):
    """ust21640 미국주식 일별 종목별 실현손익 — ``result_list`` 목록의 한 줄."""

    stex_nm: str
    """거래소코드명"""
    stk_nm: str
    """종목명"""
    crnc_code: str
    """통화코드"""
    cntr_sellq: str
    """체결매도수량"""
    avg_buy_uv: str
    """매입평균가"""
    cntr_sella: str
    """체결매도가"""
    pl_amt: str
    """실현손익"""
    pl_rt: str
    """실현수익률"""
    stk_cd: str
    """종목코드"""
    cmsn: str
    """수수료"""
    altx: str
    """제세금"""
    exch_rate: str
    """환율"""
    natn_nm: str
    """국가명"""


class USDailyRealizedPnlByStockResponse(KiwoomResponse, total=False):
    """ust21640 미국주식 일별 종목별 실현손익 — ``api.us.account.daily_realized_pnl_by_stock()``
    응답."""

    tot_pl_amt: str
    """총실현손익"""
    tot_pl_amt_krw: str
    """총실현손익(원)"""
    result_list: list[USDailyRealizedPnlByStockItem]
    """결과리스트"""


class USDailyStockReturnItem(TypedDict, total=False):
    """usa21730 미국주식 일별종목수익률현황 — ``result_list`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    frst_base_dt: str
    """최초기준일"""
    last_base_dt: str
    """최종기준일"""
    pl_amt: str
    """매매수익"""
    prft_rt: str
    """수익률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    frst_stk_evlta: str
    """최초주식평가금"""
    last_stk_evlta: str
    """최종주식평가금"""
    frst_qty: str
    """최초수량"""
    last_qty: str
    """최종수량"""
    buy_qty: str
    """매수수량 — 단위: 1주"""
    sell_qty: str
    """매도수량 — 단위: 1주"""
    buy_amt: str
    """매수금 — 단위: 1주"""
    sell_amt: str
    """매도금 — 단위: 1주"""
    frgn_stk_inq_amt: str
    """입고평가금"""
    frgn_stk_outq_amt: str
    """출고평가금"""
    cmsn_tax: str
    """수수료+세금"""
    dvid_amt: str
    """배당금"""
    crnc_code: str
    """통화코드"""


class USDailyStockReturnResponse(KiwoomResponse, total=False):
    """usa21730 미국주식 일별종목수익률현황 — ``api.us.account.daily_stock_return()`` 응답."""

    result_list: list[USDailyStockReturnItem]
    """결과리스트"""


class USDepositDetailResponse(KiwoomResponse, total=False):
    """ust21160 미국주식 예수금 상세 — ``api.us.account.deposit_detail()`` 응답."""

    won_entr: str
    """원화 예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    won_dfr_amt: str
    """미수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    won_etc_loana: str
    """기타 대여금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    krw_ord_set_amt: str
    """해외원화주문설정금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    usd_exch_rate: str
    """매도환율(USD) — 세자릿수 콤마, 소수점 둘째 자리까지 포맷된 숫자"""
    d0_setl_dt: str
    """D0 국내결제일자 — YYYYMMDD"""
    d0_won_conv_alow_ch: str
    """D0 원화환산추정인출가능금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d0_usd_fx_entr: str
    """D0 외화예수금(USD)"""
    d1_setl_dt: str
    """D1 국내결제일자"""
    d1_won_conv_alow_ch: str
    """D1 원화환산추정인출가능금"""
    d1_usd_fx_entr: str
    """D1 외화예수금(USD)"""
    d1_usd_exct_amt: str
    """D1 해외정산금(USD)"""
    d1_usd_buy_excta: str
    """D1 해외매수정산금(USD)"""
    d1_usd_sell_excta: str
    """D1 해외매도정산금(USD)"""
    d2_setl_dt: str
    """D2 국내결제일자 — YYYYMMDD"""
    d2_won_conv_alow_ch: str
    """D2 원화환산추정인출가능금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d2_usd_fx_entr: str
    """D2 외화예수금(USD)"""
    d2_usd_exct_amt: str
    """D2 해외정산금(USD)"""
    d2_usd_buy_excta: str
    """D2 해외매수정산금(USD)"""
    d2_usd_sell_excta: str
    """D2 해외매도정산금(USD)"""
    d3_setl_dt: str
    """D3 국내결제일자 — YYYYMMDD"""
    d3_won_conv_alow_ch: str
    """D3 원화환산추정인출가능금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d3_usd_fx_entr: str
    """D3 외화예수금(USD)"""
    d3_usd_exct_amt: str
    """D3 해외정산금(USD)"""
    d3_usd_buy_excta: str
    """D3 해외매수정산금(USD)"""
    d3_usd_sell_excta: str
    """D3 해외매도정산금(USD)"""
    d4_setl_dt: str
    """D4 국내결제일자 — YYYYMMDD"""
    d4_won_conv_alow_ch: str
    """D4 원화환산추정인출가능금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    d4_usd_fx_entr: str
    """D4 외화예수금(USD)"""
    d4_usd_exct_amt: str
    """D4 해외정산금(USD)"""
    d4_usd_buy_excta: str
    """D4 해외매수정산금(USD)"""
    d4_usd_sell_excta: str
    """D4 해외매도정산금(USD)"""


class USDepositValuationByCurrencyItem(TypedDict, total=False):
    """ust21120 통화별 예수금 및 증권 평가금현황 — ``result_list`` 목록의 한 줄."""

    crnc_code: str
    """통화코드"""
    fx_entr: str
    """외화예수금 — 소수점 및 소수점 이하2자리 포함"""
    evlt_amt: str
    """해외증권평가금 — 소수점 및 소수점 이하2자리 포함"""
    crnc_rt: str
    """기준환율 — 소수점 및 소수점 이하2자리 포함"""
    chg_entr: str
    """환전예수금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    chg_evlt_amt: str
    """환전평가금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    evlt_amt_wght: str
    """평가금액비중 — 소수점 둘째 자리까지 포맷된 숫자"""


class USDepositValuationByCurrencyResponse(KiwoomResponse, total=False):
    """ust21120 통화별 예수금 및 증권 평가금현황 —
    ``api.us.account.deposit_valuation_by_currency()`` 응답."""

    won_entr: str
    """예수금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    aset_evlt_amt: str
    """원화추정자산 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    result_list: list[USDepositValuationByCurrencyItem]
    """결과리스트"""


class USDepositValuationByCurrencyOnDateItem(TypedDict, total=False):
    """ust21132 특정일 통화별 예수금 및 증권 평가금 — ``result_list`` 목록의 한 줄."""

    crnc_code: str
    """통화코드"""
    fx_entr: str
    """외화예수금 — 소수점 및 소수점 이하2자리 포함"""
    evlt_amt: str
    """해외증권평가금 — 소수점 및 소수점 이하2자리 포함"""
    crnc_rt: str
    """기준환율 — 소수점 및 소수점 이하2자리 포함"""
    chg_entr: str
    """환전예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    chg_evlt_amt: str
    """환전평가금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    evlt_amt_wght: str
    """평가금액비중 — 소수점 둘째 자리까지 포맷된 숫자"""


class USDepositValuationByCurrencyOnDateResponse(KiwoomResponse, total=False):
    """ust21132 특정일 통화별 예수금 및 증권 평가금 —
    ``api.us.account.deposit_valuation_by_currency_on_date()`` 응답."""

    won_entr: str
    """예수금 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tot_evlt_amt: str
    """총평가금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    book_amt: str
    """총매입금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tot_pl: str
    """총손익금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    tot_pl_rt: str
    """총수익률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    aset_evlt_amt: str
    """원화추정자산 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    result_list: list[USDepositValuationByCurrencyOnDateItem]
    """결과리스트"""


class USKrwWithdrawableAmountResponse(KiwoomResponse, total=False):
    """ust21111 원화출금가능 금액 조회(원화대용 포함) — ``api.us.account.krw_withdrawable_amount()``
    응답."""

    rgst_abnd_tp: str
    """원화대용등록해지구분 — 원화대용약정등록상태 1:신청,2:해지 또는 미신청"""
    krw_pymn_alow_amt: str
    """원화출금가능금액 — 원화대용포함한 원화출금가능금액"""
    krw_repl_abnd_amt: str
    """원화대용해지가능금액"""


class USLedgerBalanceItem(TypedDict, total=False):
    """ust21070 미국주식 원장잔고확인 — ``result_list`` 목록의 한 줄."""

    stex_nm: str
    """거래소명"""
    crnc_code: str
    """통화코드"""
    stk_cd: str
    """종목코드"""
    frgn_stk_nm: str
    """종목명"""
    qty: str
    """결제기준수량"""
    poss_qty: str
    """보유수량"""
    sell_alowq: str
    """매도가능수량"""
    pred_cntr_sellq: str
    """전일매도수량"""
    pred_cntr_buyq: str
    """전일매수수량"""
    tdy_cntr_sellq: str
    """금일매도수량"""
    tdy_cntr_buyq: str
    """금일매수수량"""
    frgn_stk_book_uv: str
    """매입단가"""
    now_pric: str
    """현재가"""
    evlt_amt: str
    """평가금액"""
    pl_amt: str
    """손익금액"""
    pl_rt: str
    """손익율(%)"""
    evlt_amt_krw: str
    """평가금액(원)"""
    pl_amt_krw: str
    """손익금액(원)"""
    natn_nm: str
    """국가명"""
    exch_rate: str
    """환율"""
    frgn_stk_book_uv_krw: str
    """매입단가(원)"""
    now_pric_krw: str
    """현재가(원)"""
    frgn_stk_book_amt: str
    """매입금액"""
    frgn_stk_book_amt_krw: str
    """매입금액(원)"""


class USLedgerBalanceResponse(KiwoomResponse, total=False):
    """ust21070 미국주식 원장잔고확인 — ``api.us.account.ledger_balance()`` 응답."""

    crnc_code: str
    """통화코드 — USD"""
    tot_evlt_amt: str
    """총평가금액"""
    tot_prch_amt: str
    """총매입금액"""
    tot_pl_amt: str
    """총손익금액"""
    tot_pl_rt: str
    """총수익율"""
    tdy_book_amt: str
    """당일실현손익매입금액"""
    tdy_pl_amt: str
    """당일실현손익"""
    tdy_pl_rt: str
    """당일실현손익율(%)"""
    tot_evlt_amt_krw: str
    """총평가금액(원)"""
    tot_prch_amt_krw: str
    """총매입금액(원)"""
    tot_pl_amt_krw: str
    """총손익금액(원)"""
    tdy_book_amt_krw: str
    """당일실현손익매입금액(원)"""
    tdy_pl_amt_krw: str
    """당일실현손익(원)"""
    result_list: list[USLedgerBalanceItem]
    """결과리스트"""


class USLedgerValuationItem(TypedDict, total=False):
    """ust21121 해외증권 원장 평가금액현황 — ``result_list`` 목록의 한 줄."""

    natn_nm: str
    """국가명"""
    stex_nm: str
    """거래소코드명"""
    crnc_code: str
    """통화코드"""
    crnc_nm: str
    """통화코드명"""
    evlt_amt: str
    """평가금액"""
    chg_evlt_amt: str
    """환전평가금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    pl_rt: str
    """평가수익율(%) — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    pl_amt: str
    """평가손익"""
    chg_profit_amt: str
    """환전평가손익 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    evlt_amt_wght: str
    """평가금액비중 — 소수점 둘째 자리까지 포맷된 숫자"""


class USLedgerValuationResponse(KiwoomResponse, total=False):
    """ust21121 해외증권 원장 평가금액현황 — ``api.us.account.ledger_valuation()`` 응답."""

    result_list: list[USLedgerValuationItem]
    """결과리스트"""


class USMonthlyAccountReturnItem(TypedDict, total=False):
    """usa21680 미국주식 월별계좌수익률현황 — ``result_list`` 목록의 한 줄."""

    base_dt: str
    """기준일"""
    stk_evlta: str
    """주식평가금"""
    pl_amt: str
    """손익금액"""
    dvid_amt: str
    """배당금액"""
    cmsn_tax: str
    """수수료+세금"""
    acum_pl_amt: str
    """누적손익"""
    pymn_amt: str
    """출금금액"""
    dast: str
    """예탁자산"""
    dly_amt: str
    """연체금액"""
    sell_amt: str
    """매도금액"""
    buy_amt: str
    """매수금액"""
    prft_rt: str
    """수익률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    frgn_stk_outq_amt: str
    """출고금액"""
    frgn_stk_inq_amt: str
    """입고금액"""
    ina_amt: str
    """입금금액"""
    exrt: str
    """환율"""


class USMonthlyAccountReturnResponse(KiwoomResponse, total=False):
    """usa21680 미국주식 월별계좌수익률현황 — ``api.us.account.monthly_account_return()`` 응답."""

    result_list: list[USMonthlyAccountReturnItem]
    """결과리스트"""


class USMonthlyRealizedPnlItem(TypedDict, total=False):
    """ust21661 미국주식 월별 실현손익 — ``result_list`` 목록의 한 줄."""

    trde_dt: str
    """매매일자"""
    buy_amt: str
    """매수금액"""
    sell_amt: str
    """매도금액"""
    pl_amt: str
    """실현손익금액"""
    cmsn: str
    """수수료"""
    tax: str
    """세금"""


class USMonthlyRealizedPnlResponse(KiwoomResponse, total=False):
    """ust21661 미국주식 월별 실현손익 — ``api.us.account.monthly_realized_pnl()`` 응답."""

    tot_buy_amt: str
    """총매수금액"""
    tot_sell_amt: str
    """총매도금액"""
    tot_pl_amt: str
    """총실현손익금액"""
    tot_cmsn: str
    """수수료합"""
    tot_tax: str
    """세금합"""
    result_list: list[USMonthlyRealizedPnlItem]
    """결과리스트"""


class USMonthlyStockReturnItem(TypedDict, total=False):
    """usa21731 미국주식 월별종목수익률현황 — ``result_list`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    frst_base_dt: str
    """최초기준일"""
    last_base_dt: str
    """최종기준일"""
    pl_amt: str
    """매매수익"""
    prft_rt: str
    """수익률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    frst_stk_evlta: str
    """최초주식평가금"""
    last_stk_evlta: str
    """최종주식평가금"""
    frst_qty: str
    """최초수량"""
    last_qty: str
    """최종수량"""
    buy_qty: str
    """매수수량 — 단위: 1주"""
    sell_qty: str
    """매도수량 — 단위: 1주"""
    buy_amt: str
    """매수금 — 단위: 1주"""
    sell_amt: str
    """매도금 — 단위: 1주"""
    frgn_stk_inq_amt: str
    """입고평가금"""
    frgn_stk_outq_amt: str
    """출고평가금"""
    cmsn_tax: str
    """수수료+세금"""
    dvid_amt: str
    """배당금"""
    crnc_code: str
    """통화코드"""


class USMonthlyStockReturnResponse(KiwoomResponse, total=False):
    """usa21731 미국주식 월별종목수익률현황 — ``api.us.account.monthly_stock_return()`` 응답."""

    result_list: list[USMonthlyStockReturnItem]
    """결과리스트"""


class USOrdersByPeriodItem(TypedDict, total=False):
    """ust21180 미국주식 기간별 주문내역 — ``result_list`` 목록의 한 줄."""

    ord_dt: str
    """주문일 — YYYYMMDD"""
    ord_no: str
    """주문번호"""
    crnc_code: str
    """해당통화코드"""
    stk_cd: str
    """종목코드"""
    trde_tp: str
    """매매구분"""
    ord_qty: str
    """주문수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    cntr_qty: str
    """체결수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    mdfy_qty: str
    """정정수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    cncl_qty: str
    """취소수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    rsrv_tp: str
    """예약구분"""
    oppo_trde_tp_nm: str
    """반대매매구분명"""
    inpt_chnl_tp_nm: str
    """입력매체명"""
    ord_time: str
    """주문시간 — HH:mm:ss"""
    crnc_nm: str
    """통화명"""
    stex_nm: str
    """거래소명"""
    stk_nm: str
    """종목명"""
    slby_tp_nm: str
    """매도매수구분명 — "1:매도"""
    ord_uv: str
    """주문단가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    stop_pric: str
    """STOP가격 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    cntr_uv: str
    """체결단가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    mdfy_uv: str
    """정정단가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    ord_remnq: str
    """주문잔량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    cntr_amt: str
    """체결금액"""
    comm_ord_tp_nm: str
    """통신주문구분명"""


class USOrdersByPeriodResponse(KiwoomResponse, total=False):
    """ust21180 미국주식 기간별 주문내역 — ``api.us.account.orders_by_period()`` 응답."""

    result_list: list[USOrdersByPeriodItem]
    """결과리스트"""


class USOverseasDepositItem(TypedDict, total=False):
    """ust21110 해외주식 예수금 — ``result_list`` 목록의 한 줄."""

    crnc_code: str
    """통화코드"""
    crnc_nm: str
    """통화명"""
    fc_entra: str
    """외화예수금"""
    fc_pymn_alowa: str
    """외화출금가능금액"""
    futr_repl_profa: str
    """선물대용증거금"""
    fc_booka: str
    """외화장부금액"""
    fc_ord_alowa: str
    """외화주문가능금액"""
    futr_profa_booka: str
    """선물증거금장부금액"""
    fc_ch_uncla: str
    """외화현금미수금"""
    fc_etc_loana: str
    """외화기타대여금"""


class USOverseasDepositResponse(KiwoomResponse, total=False):
    """ust21110 해외주식 예수금 — ``api.us.account.overseas_deposit()`` 응답."""

    krw_entra: str
    """원화예수금"""
    ch_uncla: str
    """현금미수금"""
    etc_loana: str
    """기타대여금"""
    result_list: list[USOverseasDepositItem]
    """결과리스트 — 50"""


class USPeriodReturnResponse(KiwoomResponse, total=False):
    """ust21650 미국주식 기간별 수익률 현황 — ``api.us.account.period_return()`` 응답."""

    fr_entr: str
    """기간초예수금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    fr_dfr_amt: str
    """기간초현금미수금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    fr_etc_loana: str
    """기간초기타대여금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    fr_fc_entr: str
    """기간초외화예수금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    fr_fc_dfr_amt: str
    """기간초외화미수금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    fr_fc_etc_loana: str
    """기간초외화기타대여금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    fr_frgn_stk_evltv: str
    """기간초해외증권평가금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    fr_tot_evltv: str
    """기간초순자산액계 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    to_entr: str
    """기간말예수금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    to_dfr_amt: str
    """기간말현금미수금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    to_etc_loana: str
    """기간말기타대여금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    to_fc_entr: str
    """기간말외화예수금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    to_fc_dfr_amt: str
    """기간말외화미수금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    to_fc_etc_loana: str
    """기간말외화기타대여금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    to_frgn_stk_evltv: str
    """기간말해외증권평가금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    to_tot_evltv: str
    """기간말순자산액계 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    fc_rcpta: str
    """기간내총외화입금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    fc_payma: str
    """기간내총외화출금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    chg_rcpta: str
    """기간내외화매도 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    chg_payma: str
    """기간내외화매수 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    frgn_stk_inqa: str
    """기간내해외증권입고 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    frgn_stk_outqa: str
    """기간내해외증권출고 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    invt_bsamt: str
    """투자원금평잔 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    evlt_profit: str
    """평가손익 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    profit_rate: str
    """수익율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    io_bsamt: str
    """기간내총입출금고평잔 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    tern_rt: str
    """회전율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class USRealizedPnlItem(TypedDict, total=False):
    """ust21530 미국주식 실현손익 — ``result_list`` 목록의 한 줄."""

    sell_dt: str
    """매도일자"""
    stk_cd: str
    """종목코드"""
    frgn_stk_nm: str
    """종목명"""
    sell_qty: str
    """청산수량"""
    avg_buy_uv: str
    """매입평균가"""
    buy_amt: str
    """매입금액"""
    avg_sell_uv: str
    """매도평균가"""
    sell_amt: str
    """매도금액"""
    cmsn_tax: str
    """수수료제세금"""
    pl_amt: str
    """손익금액"""
    pl_rt: str
    """실현수익률(%)"""
    prch_exrt: str
    """매입환율"""
    sell_exrt: str
    """매도환율"""
    krw_chg_dfrn_pl_amt: str
    """환차손익(원)"""
    krw_chg_pl_amt: str
    """환실현손익(원)"""
    comm_ord_tp: str
    """매체구분"""
    stex_nm: str
    """거래소명"""
    natn_nm: str
    """국가명"""


class USRealizedPnlResponse(KiwoomResponse, total=False):
    """ust21530 미국주식 실현손익 — ``api.us.account.realized_pnl()`` 응답."""

    tot_sell_amt: str
    """총매도금액"""
    tot_buy_amt: str
    """총매수금액"""
    tot_cmsn_tax: str
    """총수수료제세금"""
    tot_exct_amt: str
    """총정산금액"""
    tot_pl_amt: str
    """총손익금액"""
    tot_pl_rt: str
    """총실현수익률(%)"""
    result_list: list[USRealizedPnlItem]
    """결과리스트"""


class USTodayOrderExecutionsItem(TypedDict, total=False):
    """ust21510 미국주식 당일 주문체결 확인 — ``result_list`` 목록의 한 줄."""

    ord_no: str
    """주문번호"""
    orig_ord_no: str
    """원주문번호"""
    stex_nm: str
    """거래소명"""
    crnc_code: str
    """통화코드"""
    stk_cd: str
    """종목코드"""
    frgn_stk_nm: str
    """종목명"""
    frgn_trde_tp: str
    """매매구분 — 00:지정가,03:시장가,11:Enhanced Limit Order,12:Special Limit Order,30:Limit On
    Close,33:Market On Close,34:Stop Limit,35:Stop Market,36:VWAP,37:TWAP"""
    frgn_trde_nm: str
    """매매구분명"""
    slby_tp: str
    """매도매수구분 — 1:매도,2:매수"""
    slby_tp_nm: str
    """매도매수구분명"""
    ord_qty: str
    """주문수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    ord_uv: str
    """주문단가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    stop_pric: str
    """STOP가격 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    cntr_qty: str
    """체결수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    cntr_uv: str
    """체결단가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    cnfm_qty: str
    """확인수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    ord_remnq: str
    """주문잔량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    ord_time: str
    """주문시간 — HH:mm:ss"""
    ord_resp_time: str
    """주문응답시간 — HH:mm:ss"""
    ord_stat: str
    """주문상태명"""
    rsrv_tp: str
    """예약주문구분 — 0:일반, 1:예약"""
    natn_nm: str
    """국가명"""
    cntr_time: str
    """체결시간"""


class USTodayOrderExecutionsResponse(KiwoomResponse, total=False):
    """ust21510 미국주식 당일 주문체결 확인 — ``api.us.account.today_order_executions()`` 응답."""

    result_list: list[USTodayOrderExecutionsItem]
    """조회결과리스트"""


class USTodayRealizedPnlItem(TypedDict, total=False):
    """ust21630 미국주식 당일 실현손익 — ``result_list`` 목록의 한 줄."""

    stex_nm: str
    """거래소코드명"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    crnc_code: str
    """통화코드"""
    cntr_sellq: str
    """체결매도수량"""
    avg_buy_uv: str
    """매입평균가"""
    cntr_sella: str
    """체결매도가"""
    tdy_pl_amt: str
    """당일실현손익"""
    pl_rt: str
    """실현수익률"""
    cmsn: str
    """수수료"""
    altx: str
    """제세금"""
    exch_rate: str
    """환율"""
    natn_nm: str
    """국가명"""


class USTodayRealizedPnlResponse(KiwoomResponse, total=False):
    """ust21630 미국주식 당일 실현손익 — ``api.us.account.today_realized_pnl()`` 응답."""

    tot_tdy_pl_amt: str
    """총당일실현손익"""
    tot_tdy_pl_amt_krw: str
    """총당일실현손익(원)"""
    result_list: list[USTodayRealizedPnlItem]
    """결과리스트"""


class USTodayRealizedPnlByStockItem(TypedDict, total=False):
    """ust21170 미국주식 당일 종목별 실현손익 — ``result_list`` 목록의 한 줄."""

    stex_nm: str
    """거래소명"""
    crnc_code: str
    """통화코드"""
    stk_cd: str
    """종목코드"""
    frgn_stk_nm: str
    """종목명"""
    tdy_pl_amt: str
    """당일실현손익금액 — 소수점 넷째 자리까지 포맷된 숫자"""
    evlt_pl_amt: str
    """평가손익금액 — 소수점 넷째 자리까지 포맷된 숫자"""
    evlt_pl_rt: str
    """평가수익율(%) — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    prch_uv: str
    """매입단가 — 소수점 넷째 자리까지 포맷된 숫자"""
    poss_qty: str
    """보유수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    sell_alowq: str
    """매도가능수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    now_pric: str
    """현재가 — 소수점 넷째 자리까지 포맷된 숫자"""
    prch_amt: str
    """매입금액 — 소수점 넷째 자리까지 포맷된 숫자"""
    evlt_amt: str
    """평가금액 — 소수점 넷째 자리까지 포맷된 숫자"""
    prch_exrt: str
    """매입환율 — 소수점 둘째 자리까지 포맷된 숫자"""
    sell_exrt: str
    """매도환율 — 소수점 둘째 자리까지 포맷된 숫자"""
    krw_chg_dfrn_pl_amt: str
    """환차손익(원) — 단위: 원, 좌측 0-padding 처리된 15자리 숫자"""
    krw_chg_pl_amt: str
    """환실현손익(원) — 단위: 원, 좌측 0-padding 처리된 15자리 숫자"""
    evlt_amt_cmsn: str
    """평가금액수수료 — 소수점 넷째 자리까지 포맷된 숫자"""
    evlt_amt_tax: str
    """평가금액세금 — 소수점 넷째 자리까지 포맷된 숫자"""
    natn_nm: str
    """국가명"""


class USTodayRealizedPnlByStockResponse(KiwoomResponse, total=False):
    """ust21170 미국주식 당일 종목별 실현손익 — ``api.us.account.today_realized_pnl_by_stock()``
    응답."""

    crnc_code: str
    """통화코드 — 거래소전체 KRW"""
    tot_evlt_amt: str
    """총평가금액 — 소수점 넷째 자리까지 포맷된 숫자"""
    tot_prch_amt: str
    """총매입금액 — 소수점 넷째 자리까지 포맷된 숫자"""
    tot_pl_amt: str
    """총손익금액 — 소수점 넷째 자리까지 포맷된 숫자"""
    tot_pl_rt: str
    """총수익율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    tdy_pl_amt: str
    """당일실현손익 — 소수점 넷째 자리까지 포맷된 숫자"""
    prsm_aseta_krw: str
    """추정자산(원) — 단위: 원, 좌측 0-padding 처리된 15자리 숫자"""
    result_list: list[USTodayRealizedPnlByStockItem]
    """결과리스트"""


class USTodayTradesItem(TypedDict, total=False):
    """ust21610 미국주식 당일매매 — ``result_list`` 목록의 한 줄."""

    stex_nm: str
    """거래소코드명"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    tdy_avg_buy_uv: str
    """금일매수평균가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    tdy_buyq: str
    """금일매수수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tdy_buy_amt: str
    """금일매입금액 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    tdy_avg_sell_uv: str
    """금일매도평균가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    tdy_sellq: str
    """금일매도수량 — 단위: 1주, 좌측 0-padding 처리된 부호 포함 15자리 숫자"""
    tdy_sell_amt: str
    """금일매도금액 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    cmsn_altx: str
    """수수료제세금 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    pl_amt: str
    """실현손익 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    pl_rt: str
    """실현손익률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    bf_prch_uv: str
    """이전매입가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    exch_rate: str
    """기준환율 — 소수점 둘째 자리까지 포맷된 숫자"""


class USTodayTradesResponse(KiwoomResponse, total=False):
    """ust21610 미국주식 당일매매 — ``api.us.account.today_trades()`` 응답."""

    tot_sell_amt: str
    """총매도금액 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    tot_buy_amt: str
    """총매수금액 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    tot_cmsn_altx: str
    """총수수료제세금 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    tot_exct_amt: str
    """총정산금액 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    tot_pl_amt: str
    """총실현손익 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    tot_pl_rt: str
    """총실현손익률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    exch_rate: str
    """기준환율 — 소수점 둘째 자리까지 포맷된 숫자"""
    result_list: list[USTodayTradesItem]
    """결과리스트"""


class USTodayTradesSummaryItem(TypedDict, total=False):
    """ust21620 미국주식 당일매매정리 — ``result_list`` 목록의 한 줄."""

    stex_nm: str
    """거래소코드명"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    slby_tp_nm: str
    """매도수구분명 — 매수인경우'+',매도인경우'-'"""
    crnc_code: str
    """통화코드"""
    cntr_uv: str
    """체결단가"""
    cntr_qty: str
    """체결수량"""
    engg_amt: str
    """약정금액"""
    cmsn: str
    """수수료"""
    altx: str
    """제세금"""
    exct_amt: str
    """정산금액"""
    exch_rate: str
    """환율"""
    natn_nm: str
    """국가명"""


class USTodayTradesSummaryResponse(KiwoomResponse, total=False):
    """ust21620 미국주식 당일매매정리 — ``api.us.account.today_trades_summary()`` 응답."""

    result_list: list[USTodayTradesSummaryItem]
    """결과리스트"""


class USTransactionHistoryItem(TypedDict, total=False):
    """ust21100 미국주식 거래내역 — ``result_list`` 목록의 한 줄."""

    deal_dt: str
    """거래일자"""
    deal_kind_nm: str
    """거래종류명"""
    rmrk_nm: str
    """적요명"""
    deal_amt: str
    """거래금액"""
    tax_tot_amt: str
    """소득/주민세 — 기존:세금합"""
    exct_amt: str
    """정산금액"""
    uncl_ocr: str
    """미수(원/주)"""
    fc_uncl_ocr: str
    """미수(외)"""
    entra_remn: str
    """예수금잔고"""
    deal_no: str
    """거래번호"""
    stk_nm: str
    """종목명"""
    deal_qty: str
    """거래수량"""
    fc_deal_tax: str
    """거래세(외)"""
    frgn_pay_txam: str
    """외국납부세액(외)"""
    rpym_sum: str
    """변제합"""
    fc_rpym_sum: str
    """변제합(외)"""
    fc_entra: str
    """외화예수금잔고"""
    mdia_nm: str
    """메체구분명"""
    orig_deal_no: str
    """원거래번호"""
    stk_cd: str
    """종목코드"""
    uv_exrt: str
    """거래단가/환율"""
    fc_cmsn: str
    """수수료(외)"""
    fc_exct_amt: str
    """정산금액(외)"""
    dly_sum: str
    """연체합"""
    fc_dly_sum: str
    """연체합(외)"""
    vlbl_nowrm: str
    """유가금잔"""
    stex_nm: str
    """거래소구분명"""
    fc_deal_amt: str
    """거래금액(외)"""
    proc_time: str
    """처리시간"""
    crnc_code: str
    """통화코드"""


class USTransactionHistoryResponse(KiwoomResponse, total=False):
    """ust21100 미국주식 거래내역 — ``api.us.account.transaction_history()`` 응답."""

    acnt_print: str
    """계좌번호 — 계좌번호 출력용"""
    sell_sum: str
    """매도합계"""
    buy_sum: str
    """매수합계"""
    result_list: list[USTransactionHistoryItem]
    """결과리스트"""


class USUnfilledOrdersItem(TypedDict, total=False):
    """ust21050 미국주식 원장 미체결 — ``result_list`` 목록의 한 줄."""

    ord_cntr_tp: str
    """주문종류 — 10:원주문,11:정정주문,12:취소주문"""
    ord_no: str
    """주문번호"""
    orig_ord_no: str
    """원주문번호 — 원 주문이 없는 경우 '000000000'으로 출력"""
    stex_nm: str
    """거래소명"""
    crnc_code: str
    """통화코드 — USD"""
    stk_cd: str
    """종목코드"""
    frgn_stk_nm: str
    """종목명"""
    frgn_trde_tp: str
    """매매구분 — 00:지정가,03:시장가,11:Enhanced Limit Order,12:Special Limit Order,30:Limit On
    Close,33:Market On Close,34:Stop Limit,35:Stop Market,36:VWAP,37:TWAP"""
    frgn_trde_nm: str
    """매매구분명 — 00:지정가,03:시장가,11:Enhanced Limit Order,12:Special Limit Order,30:Limit On
    Close,33:Market On Close,34:Stop Limit,35:Stop Market,36:VWAP,37:TWAP"""
    slby_tp: str
    """매도매수구분 — 1:매도,2:매수"""
    slby_tp_nm: str
    """매도매수구분명 — 1:매도,2:매수"""
    ord_qty: str
    """주문수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    ord_uv: str
    """주문단가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    stop_pric: str
    """STOP가격 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    cntr_qty: str
    """체결수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    cntr_uv: str
    """체결단가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    mdfy_qty: str
    """정정수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    mdfy_uv: str
    """정정단가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    cncl_qty: str
    """취소수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    ord_remnq: str
    """주문잔량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    ord_time: str
    """주문시간 — HH:mm:ss"""
    ord_resp_time: str
    """주문응답시간 — HH:mm:ss"""
    ord_stat: str
    """주문상태명"""
    rsrv_tp: str
    """예약주문구분 — 0:일반,1:예약"""
    natn_nm: str
    """국가명"""


class USUnfilledOrdersResponse(KiwoomResponse, total=False):
    """ust21050 미국주식 원장 미체결 — ``api.us.account.unfilled_orders()`` 응답."""

    result_list: list[USUnfilledOrdersItem]
    """결과리스트"""


class USValuationOnDateItem(TypedDict, total=False):
    """ust21131 해외증권 특정일 평가금액 — ``result_list`` 목록의 한 줄."""

    natn_nm: str
    """국가명"""
    stex_nm: str
    """거래소코드명"""
    crnc_code: str
    """통화코드"""
    crnc_nm: str
    """통화코드명"""
    evlt_amt: str
    """평가금액 — 단위: USD, 소수점 둘째 자리까지 포맷된 숫자"""
    chg_evlt_amt: str
    """환전평가금액 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    pl_rt: str
    """평가수익율(%) — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    pl_amt: str
    """평가손익 — 단위: USD, 소수점 둘째 자리까지 포맷된 숫자"""
    chg_profit_amt: str
    """환전평가손익 — 단위: 원, 좌측 0-padding 처리된 부호 포함 12자리 숫자"""
    evlt_amt_wght: str
    """평가금액비중 — 소수점 둘째 자리까지 포맷된 숫자"""


class USValuationOnDateResponse(KiwoomResponse, total=False):
    """ust21131 해외증권 특정일 평가금액 — ``api.us.account.valuation_on_date()`` 응답."""

    result_list: list[USValuationOnDateItem]
    """결과리스트"""


class USYearlyAccountReturnItem(TypedDict, total=False):
    """usa21690 미국주식 연도별계좌수익률현황 — ``result_list`` 목록의 한 줄."""

    base_dt: str
    """기준일"""
    stk_evlta: str
    """주식평가금"""
    pl_amt: str
    """손익금액"""
    dvid_amt: str
    """배당금액"""
    cmsn_tax: str
    """수수료+세금"""
    acum_pl_amt: str
    """누적손익"""
    pymn_amt: str
    """출금금액"""
    dast: str
    """예탁자산"""
    dly_amt: str
    """연체금액"""
    sell_amt: str
    """매도금액"""
    buy_amt: str
    """매수금액"""
    prft_rt: str
    """수익률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    frgn_stk_outq_amt: str
    """출고금액"""
    frgn_stk_inq_amt: str
    """입고금액"""
    ina_amt: str
    """입금금액"""
    exrt: str
    """환율"""


class USYearlyAccountReturnResponse(KiwoomResponse, total=False):
    """usa21690 미국주식 연도별계좌수익률현황 — ``api.us.account.yearly_account_return()`` 응답."""

    result_list: list[USYearlyAccountReturnItem]
    """결과리스트"""


class USYearlyStockReturnItem(TypedDict, total=False):
    """usa21732 미국주식 연도별종목수익률현황 — ``result_list`` 목록의 한 줄."""

    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    frst_base_dt: str
    """최초기준일"""
    last_base_dt: str
    """최종기준일"""
    pl_amt: str
    """매매수익"""
    prft_rt: str
    """수익률"""
    frst_stk_evlta: str
    """최초주식평가금"""
    last_stk_evlta: str
    """최종주식평가금"""
    frst_qty: str
    """최초수량"""
    last_qty: str
    """최종수량"""
    buy_qty: str
    """매수수량 — 단위: 1주"""
    sell_qty: str
    """매도수량 — 단위: 1주"""
    buy_amt: str
    """매수금 — 단위: 1주"""
    sell_amt: str
    """매도금 — 단위: 1주"""
    frgn_stk_inq_amt: str
    """입고평가금"""
    frgn_stk_outq_amt: str
    """출고평가금"""
    cmsn_tax: str
    """수수료+세금"""
    dvid_amt: str
    """배당금"""
    crnc_code: str
    """통화코드"""


class USYearlyStockReturnResponse(KiwoomResponse, total=False):
    """usa21732 미국주식 연도별종목수익률현황 — ``api.us.account.yearly_stock_return()`` 응답."""

    result_list: list[USYearlyStockReturnItem]
    """결과리스트"""


class USEtfCategoryListItem(TypedDict, total=False):
    """usa10105 미국 ETF 카테고리 리스트 — ``list`` 목록의 한 줄."""

    gubun: str
    """구분"""
    cate1: str
    """카테고리1차"""
    cate1nam: str
    """카테고리1차명"""
    cate2: str
    """카테고리2차"""
    cate2nam: str
    """카테고리2차명"""


class USEtfCategoryListResponse(KiwoomResponse, total=False):
    """usa10105 미국 ETF 카테고리 리스트 — ``api.us.stock_info.etf_category_list()`` 응답."""

    list: list[USEtfCategoryListItem]
    """결과리스트"""


class USEtfEtnListItem(TypedDict, total=False):
    """usa10104 미국 ETF,ETN 리스트 — ``list`` 목록의 한 줄."""

    stex_tp: str
    """거래소구분"""
    code: str
    """종목코드"""
    cate1: str
    """카테고리1"""
    cate2: str
    """카테고리2"""
    etn: str
    """ETN여부"""
    mkgb: str
    """거래소명"""
    upnm: str
    """업종명"""


class USEtfEtnListResponse(KiwoomResponse, total=False):
    """usa10104 미국 ETF,ETN 리스트 — ``api.us.stock_info.etf_etn_list()`` 응답."""

    list: list[USEtfEtnListItem]
    """결과리스트"""


class USExchangeListItem(TypedDict, total=False):
    """usa10098 미국주식 거래소구분 조회 — ``list`` 목록의 한 줄."""

    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    mkgb: str
    """거래소명"""
    upgb: str
    """업종명"""
    isEtf: str
    """ETF 여부"""


class USExchangeListResponse(KiwoomResponse, total=False):
    """usa10098 미국주식 거래소구분 조회 — ``api.us.stock_info.exchange_list()`` 응답."""

    list: list[USExchangeListItem]
    """결과리스트"""


class USGapUpDownItem(TypedDict, total=False):
    """usa24140 미국주식 갭상승/갭하락(주식/업종) — ``result_list`` 목록의 한 줄."""

    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량"""
    open_pric: str
    """시가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    base_close_pric: str
    """전일종가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    gap_rt: str
    """갭비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    pre_high_pric: str
    """전일고가"""
    pred_trde_qty: str
    """전일거래량"""


class USGapUpDownResponse(KiwoomResponse, total=False):
    """usa24140 미국주식 갭상승/갭하락(주식/업종) — ``api.us.stock_info.gap_up_down()`` 응답."""

    result_list: list[USGapUpDownItem]
    """결과리스트"""


class USGapUpDownEtfItem(TypedDict, total=False):
    """usa24141 미국주식 갭상승/갭하락(ETF) — ``result_list`` 목록의 한 줄."""

    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량"""
    open_pric: str
    """시가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    base_close_pric: str
    """전일종가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    gap_rt: str
    """갭비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    pre_high_pric: str
    """전일고가"""
    pred_trde_qty: str
    """전일거래량"""


class USGapUpDownEtfResponse(KiwoomResponse, total=False):
    """usa24141 미국주식 갭상승/갭하락(ETF) — ``api.us.stock_info.gap_up_down_etf()`` 응답."""

    result_list: list[USGapUpDownEtfItem]
    """결과리스트"""


class USIndexListItem(TypedDict, total=False):
    """usa10102 미국지수 리스트 — ``list`` 목록의 한 줄."""

    index_cd: str
    """지수코드"""
    index_nm: str
    """지수명"""
    index_enm: str
    """지수영문명"""


class USIndexListResponse(KiwoomResponse, total=False):
    """usa10102 미국지수 리스트 — ``api.us.stock_info.index_list()`` 응답."""

    list: list[USIndexListItem]
    """결과리스트"""


class USNearHighLowItem(TypedDict, total=False):
    """usa20970 미국주식 고가/저가 접근(주식/업종) — ``result_list`` 목록의 한 줄."""

    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량"""
    sel_bid: str
    """매도호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_bid: str
    """매수호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """당일고가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """당일저가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""


class USNearHighLowResponse(KiwoomResponse, total=False):
    """usa20970 미국주식 고가/저가 접근(주식/업종) — ``api.us.stock_info.near_high_low()`` 응답."""

    result_list: list[USNearHighLowItem]
    """결과리스트"""


class USNearHighLowEtfItem(TypedDict, total=False):
    """usa20971 미국주식 고가/저가 접근(ETF) — ``result_list`` 목록의 한 줄."""

    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량"""
    sel_bid: str
    """매도호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_bid: str
    """매수호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """당일고가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """당일저가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""


class USNearHighLowEtfResponse(KiwoomResponse, total=False):
    """usa20971 미국주식 고가/저가 접근(ETF) — ``api.us.stock_info.near_high_low_etf()`` 응답."""

    result_list: list[USNearHighLowEtfItem]
    """결과리스트"""


class USNearHighLowWatchlistItem(TypedDict, total=False):
    """usa20972 미국주식 고가/저가 접근(관심종목) — ``result_list`` 목록의 한 줄."""

    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    acc_trde_qty: str
    """누적거래량"""
    tp: str
    """신종목구분자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_bid: str
    """(최우선)매도호가 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    buy_bid: str
    """(최우선)매수호가 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    high_pric: str
    """고가 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    low_pric: str
    """저가 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class USNearHighLowWatchlistResponse(KiwoomResponse, total=False):
    """usa20972 미국주식 고가/저가 접근(관심종목) — ``api.us.stock_info.near_high_low_watchlist()``
    응답."""

    result_list: list[USNearHighLowWatchlistItem]
    """결과리스트"""


class USNewHighLowItem(TypedDict, total=False):
    """usa24100 미국주식 신고가/신저가(주식/업종) — ``result_list`` 목록의 한 줄."""

    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량"""
    pre_trde_rt: str
    """전일거래대비 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_bid: str
    """매도호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_bid: str
    """매수호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """250일고가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """250일저가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    pred_trde_qty: str
    """전일거래량"""


class USNewHighLowResponse(KiwoomResponse, total=False):
    """usa24100 미국주식 신고가/신저가(주식/업종) — ``api.us.stock_info.new_high_low()`` 응답."""

    result_list: list[USNewHighLowItem]
    """결과리스트"""


class USNewHighLowEtfItem(TypedDict, total=False):
    """usa24101 미국주식 신고가/신저가(ETF) — ``result_list`` 목록의 한 줄."""

    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량"""
    pre_trde_rt: str
    """전일거래대비 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_bid: str
    """매도호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_bid: str
    """매수호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """250일고가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """250일저가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    pred_trde_qty: str
    """전일거래량"""


class USNewHighLowEtfResponse(KiwoomResponse, total=False):
    """usa24101 미국주식 신고가/신저가(ETF) — ``api.us.stock_info.new_high_low_etf()`` 응답."""

    result_list: list[USNewHighLowEtfItem]
    """결과리스트"""


class USPriceBandStocksItem(TypedDict, total=False):
    """usa20570 미국주식 가격대별주가(주식/업종) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_bid: str
    """매도호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_bid: str
    """매수호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    open_pric: str
    """시가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """고가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """저가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""


class USPriceBandStocksResponse(KiwoomResponse, total=False):
    """usa20570 미국주식 가격대별주가(주식/업종) — ``api.us.stock_info.price_band_stocks()``
    응답."""

    stk_num: str
    """종목수"""
    rising_stk_num: str
    """상승"""
    flat_stk_num: str
    """보합"""
    fall_stk_num: str
    """하락"""
    result_list: list[USPriceBandStocksItem]
    """결과리스트"""


class USPriceBandStocksEtfItem(TypedDict, total=False):
    """usa20571 미국주식 가격대별주가(ETF) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_bid: str
    """매도호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_bid: str
    """매수호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    open_pric: str
    """시가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """고가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """저가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""


class USPriceBandStocksEtfResponse(KiwoomResponse, total=False):
    """usa20571 미국주식 가격대별주가(ETF) — ``api.us.stock_info.price_band_stocks_etf()`` 응답."""

    stk_num: str
    """종목수"""
    rising_stk_num: str
    """상승"""
    flat_stk_num: str
    """보합"""
    fall_stk_num: str
    """하락"""
    result_list: list[USPriceBandStocksEtfItem]
    """결과리스트"""


class USPriceSurgeItem(TypedDict, total=False):
    """usa20930 미국주식 가격급등락(주식/업종) — ``result_list`` 목록의 한 줄."""

    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명한글"""
    stk_enm: str
    """영문종목명"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    base_pric: str
    """기준가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    base_pre: str
    """기준대비 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""
    sdnin_rt: str
    """급증률"""


class USPriceSurgeResponse(KiwoomResponse, total=False):
    """usa20930 미국주식 가격급등락(주식/업종) — ``api.us.stock_info.price_surge()`` 응답."""

    result_list: list[USPriceSurgeItem]
    """결과리스트"""


class USPriceSurgeEtfItem(TypedDict, total=False):
    """usa20931 미국주식 가격급등락(ETF) — ``result_list`` 목록의 한 줄."""

    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명한글"""
    stk_enm: str
    """영문종목명"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    base_pric: str
    """기준가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    base_pre: str
    """기준대비 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    acc_trde_qty: str
    """거래량"""
    sdnin_rt: str
    """급증률"""


class USPriceSurgeEtfResponse(KiwoomResponse, total=False):
    """usa20931 미국주식 가격급등락(ETF) — ``api.us.stock_info.price_surge_etf()`` 응답."""

    result_list: list[USPriceSurgeEtfItem]
    """결과리스트"""


class USPriceSurgeWatchlistItem(TypedDict, total=False):
    """usa20932 미국주식 가격급등락(관심종목) — ``result_list`` 목록의 한 줄."""

    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    base_pric: str
    """기준가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    base_pre: str
    """기준가 대비 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    acc_trde_qty: str
    """누적거래량"""
    sdnin_rt: str
    """급등락율"""


class USPriceSurgeWatchlistResponse(KiwoomResponse, total=False):
    """usa20932 미국주식 가격급등락(관심종목) — ``api.us.stock_info.price_surge_watchlist()``
    응답."""

    result_list: list[USPriceSurgeWatchlistItem]
    """결과리스트"""


class USRemainingRatioSurgeItem(TypedDict, total=False):
    """usa24210 미국주식 잔량률급증(주식/업종) — ``result_list`` 목록의 한 줄."""

    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    int: str
    """기준비율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    now_rt: str
    """현재비율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    sdnin_rt: str
    """급증률 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    tot_sel_req: str
    """총매도잔량"""
    tot_buy_req: str
    """총매수잔량"""


class USRemainingRatioSurgeResponse(KiwoomResponse, total=False):
    """usa24210 미국주식 잔량률급증(주식/업종) — ``api.us.stock_info.remaining_ratio_surge()``
    응답."""

    result_list: list[USRemainingRatioSurgeItem]
    """결과리스트"""


class USRemainingRatioSurgeEtfItem(TypedDict, total=False):
    """usa24211 미국주식 잔량률급증(ETF) — ``result_list`` 목록의 한 줄."""

    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    int: str
    """기준비율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    now_rt: str
    """현재비율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    sdnin_rt: str
    """급증률 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    tot_sel_req: str
    """총매도잔량"""
    tot_buy_req: str
    """총매수잔량"""


class USRemainingRatioSurgeEtfResponse(KiwoomResponse, total=False):
    """usa24211 미국주식 잔량률급증(ETF) — ``api.us.stock_info.remaining_ratio_surge_etf()``
    응답."""

    result_list: list[USRemainingRatioSurgeEtfItem]
    """결과리스트"""


class USSectorListItem(TypedDict, total=False):
    """usa10101 미국주식 업종리스트 — ``list`` 목록의 한 줄."""

    inds_cd: str
    """업종코드"""
    inds_nm: str
    """업종명"""
    inds_enm: str
    """업종영문명"""


class USSectorListResponse(KiwoomResponse, total=False):
    """usa10101 미국주식 업종리스트 — ``api.us.stock_info.sector_list()`` 응답."""

    list: list[USSectorListItem]
    """결과리스트"""


class USStockListItem(TypedDict, total=False):
    """usa10099 미국주식 종목리스트 — ``list`` 목록의 한 줄."""

    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    mkgb: str
    """거래소명"""
    upgb: str
    """업종명"""
    isEtf: str
    """ETF 여부"""


class USStockListResponse(KiwoomResponse, total=False):
    """usa10099 미국주식 종목리스트 — ``api.us.stock_info.stock_list()`` 응답."""

    list: list[USStockListItem]
    """결과리스트"""


class USStockLookupResponse(KiwoomResponse, total=False):
    """usa10100 미국주식 종목 조회 — ``api.us.stock_info.stock_lookup()`` 응답."""

    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    mkgb: str
    """거래소명"""
    upgb: str
    """업종명"""
    isEtf: str
    """ETF 여부"""


class USVolumeProfileConcentrationItem(TypedDict, total=False):
    """usa24220 미국주식 매물대집중(주식/업종) — ``result_list`` 목록의 한 줄."""

    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량"""
    pric_cnd_st: str
    """가격대시작"""
    pric_cnd_ed: str
    """가격대끝"""
    prps_qty: str
    """매물량"""
    prps_rt: str
    """매물비"""


class USVolumeProfileConcentrationResponse(KiwoomResponse, total=False):
    """usa24220 미국주식 매물대집중(주식/업종) —
    ``api.us.stock_info.volume_profile_concentration()`` 응답."""

    result_list: list[USVolumeProfileConcentrationItem]
    """결과리스트"""


class USVolumeProfileConcentrationEtfItem(TypedDict, total=False):
    """usa24221 미국주식 매물대집중(ETF) — ``result_list`` 목록의 한 줄."""

    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량"""
    pric_cnd_st: str
    """가격대시작"""
    pric_cnd_ed: str
    """가격대끝"""
    prps_qty: str
    """매물량"""
    prps_rt: str
    """매물비"""


class USVolumeProfileConcentrationEtfResponse(KiwoomResponse, total=False):
    """usa24221 미국주식 매물대집중(ETF) — ``api.us.stock_info.volume_profile_concentration_etf()``
    응답."""

    result_list: list[USVolumeProfileConcentrationEtfItem]
    """결과리스트"""


class USVolumeRenewalItem(TypedDict, total=False):
    """usa23400 미국주식 거래량갱신(주식/업종) — ``result_list`` 목록의 한 줄."""

    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    prev_trde_qty: str
    """이전거래량"""
    acc_trde_qty: str
    """거래량"""
    sel_bid: str
    """매도호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_bid: str
    """매수호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""


class USVolumeRenewalResponse(KiwoomResponse, total=False):
    """usa23400 미국주식 거래량갱신(주식/업종) — ``api.us.stock_info.volume_renewal()`` 응답."""

    result_list: list[USVolumeRenewalItem]
    """결과리스트"""


class USVolumeRenewalEtfItem(TypedDict, total=False):
    """usa23401 미국주식 거래량갱신(ETF) — ``result_list`` 목록의 한 줄."""

    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    prev_trde_qty: str
    """이전거래량"""
    acc_trde_qty: str
    """거래량"""
    sel_bid: str
    """매도호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_bid: str
    """매수호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""


class USVolumeRenewalEtfResponse(KiwoomResponse, total=False):
    """usa23401 미국주식 거래량갱신(ETF) — ``api.us.stock_info.volume_renewal_etf()`` 응답."""

    result_list: list[USVolumeRenewalEtfItem]
    """결과리스트"""


class USVolumeRenewalWatchlistItem(TypedDict, total=False):
    """usa23402 미국주식 거래량갱신(관심종목) — ``result_list`` 목록의 한 줄."""

    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    prev_trde_qty: str
    """이전거래량"""
    acc_trde_qty: str
    """거래량"""
    sel_bid: str
    """매도호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_bid: str
    """매수호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""


class USVolumeRenewalWatchlistResponse(KiwoomResponse, total=False):
    """usa23402 미국주식 거래량갱신(관심종목) — ``api.us.stock_info.volume_renewal_watchlist()``
    응답."""

    result_list: list[USVolumeRenewalWatchlistItem]
    """결과리스트"""


class USVolumeSurgeItem(TypedDict, total=False):
    """usa20520 미국주식 거래량급등락(주식/업종) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""
    sdnin_rt: str
    """급증률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_bid: str
    """매도호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_bid: str
    """매수호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""


class USVolumeSurgeResponse(KiwoomResponse, total=False):
    """usa20520 미국주식 거래량급등락(주식/업종) — ``api.us.stock_info.volume_surge()`` 응답."""

    result_list: list[USVolumeSurgeItem]
    """결과리스트"""


class USVolumeSurgeEtfItem(TypedDict, total=False):
    """usa20521 미국주식 거래량급등락(ETF) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""
    sdnin_rt: str
    """급증률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_bid: str
    """매도호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_bid: str
    """매수호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""


class USVolumeSurgeEtfResponse(KiwoomResponse, total=False):
    """usa20521 미국주식 거래량급등락(ETF) — ``api.us.stock_info.volume_surge_etf()`` 응답."""

    result_list: list[USVolumeSurgeEtfItem]
    """결과리스트"""


class USYearlyChangeByEtfItem(TypedDict, total=False):
    """usa26414 미국주식 연도별 등락률(ETF) — ``result_list`` 목록의 한 줄."""

    dt: str
    """연도 — 0:평균, YYYY:년도"""
    m01_prft_rt: str
    """1월 수익률"""
    m02_prft_rt: str
    """2월 수익률"""
    m03_prft_rt: str
    """3월 수익률"""
    m04_prft_rt: str
    """4월 수익률"""
    m05_prft_rt: str
    """5월 수익률"""
    m06_prft_rt: str
    """6월 수익률"""
    m07_prft_rt: str
    """7월 수익률"""
    m08_prft_rt: str
    """8월 수익률"""
    m09_prft_rt: str
    """9월 수익률"""
    m10_prft_rt: str
    """10월 수익률"""
    m11_prft_rt: str
    """11월 수익률"""
    m12_prft_rt: str
    """12월 수익률"""


class USYearlyChangeByEtfResponse(KiwoomResponse, total=False):
    """usa26414 미국주식 연도별 등락률(ETF) — ``api.us.stock_info.yearly_change_by_etf()`` 응답."""

    result_list: list[USYearlyChangeByEtfItem]
    """결과리스트"""


class USYearlyChangeBySectorItem(TypedDict, total=False):
    """usa26413 미국주식 연도별 등락률(업종) — ``result_list`` 목록의 한 줄."""

    dt: str
    """연도 — 0:평균, YYYY:년도"""
    m01_prft_rt: str
    """1월 수익률"""
    m02_prft_rt: str
    """2월 수익률"""
    m03_prft_rt: str
    """3월 수익률"""
    m04_prft_rt: str
    """4월 수익률"""
    m05_prft_rt: str
    """5월 수익률"""
    m06_prft_rt: str
    """6월 수익률"""
    m07_prft_rt: str
    """7월 수익률"""
    m08_prft_rt: str
    """8월 수익률"""
    m09_prft_rt: str
    """9월 수익률"""
    m10_prft_rt: str
    """10월 수익률"""
    m11_prft_rt: str
    """11월 수익률"""
    m12_prft_rt: str
    """12월 수익률"""


class USYearlyChangeBySectorResponse(KiwoomResponse, total=False):
    """usa26413 미국주식 연도별 등락률(업종) — ``api.us.stock_info.yearly_change_by_sector()``
    응답."""

    result_list: list[USYearlyChangeBySectorItem]
    """결과리스트"""


class USYearlyChangeByStockItem(TypedDict, total=False):
    """usa26410 미국주식 연도별 등락률(종목) — ``result_list`` 목록의 한 줄."""

    dt: str
    """연도 — 0:평균, YYYY:년도"""
    m01_prft_rt: str
    """1월 수익률"""
    m02_prft_rt: str
    """2월 수익률"""
    m03_prft_rt: str
    """3월 수익률"""
    m04_prft_rt: str
    """4월 수익률"""
    m05_prft_rt: str
    """5월 수익률"""
    m06_prft_rt: str
    """6월 수익률"""
    m07_prft_rt: str
    """7월 수익률"""
    m08_prft_rt: str
    """8월 수익률"""
    m09_prft_rt: str
    """9월 수익률"""
    m10_prft_rt: str
    """10월 수익률"""
    m11_prft_rt: str
    """11월 수익률"""
    m12_prft_rt: str
    """12월 수익률"""


class USYearlyChangeByStockResponse(KiwoomResponse, total=False):
    """usa26410 미국주식 연도별 등락률(종목) — ``api.us.stock_info.yearly_change_by_stock()``
    응답."""

    result_list: list[USYearlyChangeByStockItem]
    """결과리스트"""


class USYearlyStockChangeByEtfCategoryItem(TypedDict, total=False):
    """usa26412 미국주식 연도별 ETF 카테고리별 종목등락률 — ``result_list`` 목록의 한 줄."""

    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    m01_prft_rt: str
    """1월 수익률"""
    m02_prft_rt: str
    """2월 수익률"""
    m03_prft_rt: str
    """3월 수익률"""
    m04_prft_rt: str
    """4월 수익률"""
    m05_prft_rt: str
    """5월 수익률"""
    m06_prft_rt: str
    """6월 수익률"""
    m07_prft_rt: str
    """7월 수익률"""
    m08_prft_rt: str
    """8월 수익률"""
    m09_prft_rt: str
    """9월 수익률"""
    m10_prft_rt: str
    """10월 수익률"""
    m11_prft_rt: str
    """11월 수익률"""
    m12_prft_rt: str
    """12월 수익률"""


class USYearlyStockChangeByEtfCategoryResponse(KiwoomResponse, total=False):
    """usa26412 미국주식 연도별 ETF 카테고리별 종목등락률 —
    ``api.us.stock_info.yearly_stock_change_by_etf_category()`` 응답."""

    result_list: list[USYearlyStockChangeByEtfCategoryItem]
    """결과리스트"""


class USYearlyStockChangeBySectorItem(TypedDict, total=False):
    """usa26411 미국주식 연도별 업종별 종목등락률 — ``result_list`` 목록의 한 줄."""

    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    m01_prft_rt: str
    """1월 수익률"""
    m02_prft_rt: str
    """2월 수익률"""
    m03_prft_rt: str
    """3월 수익률"""
    m04_prft_rt: str
    """4월 수익률"""
    m05_prft_rt: str
    """5월 수익률"""
    m06_prft_rt: str
    """6월 수익률"""
    m07_prft_rt: str
    """7월 수익률"""
    m08_prft_rt: str
    """8월 수익률"""
    m09_prft_rt: str
    """9월 수익률"""
    m10_prft_rt: str
    """10월 수익률"""
    m11_prft_rt: str
    """11월 수익률"""
    m12_prft_rt: str
    """12월 수익률"""


class USYearlyStockChangeBySectorResponse(KiwoomResponse, total=False):
    """usa26411 미국주식 연도별 업종별 종목등락률 —
    ``api.us.stock_info.yearly_stock_change_by_sector()`` 응답."""

    result_list: list[USYearlyStockChangeBySectorItem]
    """결과리스트"""


_USCurrentPriceResponseKeys = TypedDict(
    "_USCurrentPriceResponseKeys",
    {
        # 52주 최고가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자
        "52wk_hgst_pric": str,
        # 52주 최고가 대비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율
        "52wk_hgst_pric_pre_rt": str,
        # 52주 최고가일 — YYYYMMDD
        "52wk_hgst_pric_dt": str,
        # 52주 최저가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자
        "52wk_lwst_pric": str,
        # 52주 최저가 대비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율
        "52wk_lwst_pric_pre_rt": str,
        # 52주 최저가일 — YYYYMMDD
        "52wk_lwst_pric_dt": str,
    },
    total=False,
)


class USCurrentPriceResponse(KiwoomResponse, _USCurrentPriceResponseKeys, total=False):
    """usa20100 미국주식 현재가 종목정보 — ``api.us.market.current_price()`` 응답."""

    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    stk_cnt: str
    """주식수 — 단위: 1주"""
    mac: str
    """시가총액 — 단위: 천USD"""
    setl_mm: str
    """결산월"""
    lg_inds_cd: str
    """대업종구분"""
    sm_inds_cd: str
    """소업종구분"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    oyr_hgst: str
    """연중최고가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    oyr_hgst_dt: str
    """연중최고가일 — YYYYMMDD"""
    oyr_hgst_pre_rt: str
    """연중최고가 대비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    oyr_lwst: str
    """연중최저가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    oyr_lwst_dt: str
    """연중최저가일 — YYYYMMDD"""
    oyr_lwst_pre_rt: str
    """연중최저가 대비율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    pre_open_pric: str
    """전일시가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    pre_high_pric: str
    """전일고가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    pre_low_pric: str
    """전일저가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    base_close_pric: str
    """전일종가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    upl_pric: str
    """상한가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    lst_pric: str
    """하한가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    trde_qty_unit: str
    """매매수량단위"""
    uncert_lv: str
    """불확실성"""
    comp_adv_tp: str
    """경쟁우위"""
    curr_unit: str
    """통화단위"""
    open_pric: str
    """시가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """고가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """저가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    trd_susp_tp: str
    """거래정지여부"""
    base_exrt: str
    """환율 — 소수점 둘째 자리까지 포맷된 숫자"""


class USDailyPricesItem(TypedDict, total=False):
    """usa20590 미국주식 일별주가 — ``result_list`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    cur_prc: str
    """현재가(종가) — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""
    trde_prica: str
    """누적금액 — 단위: 천USD"""
    open_pric: str
    """시가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """고가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """저가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    base_pric: str
    """기준가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    base_open_flu_rt: str
    """기준가대비 시가등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    base_high_flu_rt: str
    """기준가대비 고가등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    base_low_flu_rt: str
    """기준가대비 저가등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class USDailyPricesResponse(KiwoomResponse, total=False):
    """usa20590 미국주식 일별주가 — ``api.us.market.daily_prices()`` 응답."""

    result_list: list[USDailyPricesItem]
    """결과리스트"""


class USDailyTradesItem(TypedDict, total=False):
    """usa20151 미국주식 일별 체결내역 — ``result_list`` 목록의 한 줄."""

    dt: str
    """일자 — YYYYMMDD"""
    cur_prc: str
    """현재가, 종가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """누적거래량 — 단위: 1주"""


class USDailyTradesResponse(KiwoomResponse, total=False):
    """usa20151 미국주식 일별 체결내역 — ``api.us.market.daily_trades()`` 응답."""

    result_list: list[USDailyTradesItem]
    """결과리스트"""


class USOrderBookResponse(KiwoomResponse, total=False):
    """usa20101 미국주식 현재가 10호가 — ``api.us.market.order_book()`` 응답."""

    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    trde_prica: str
    """거래대금 — 단위: 천USD"""
    open_pric: str
    """시가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """고가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """저가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    bid_tm: str
    """호가시간 — HH:mm"""
    dt: str
    """일자 — YYYYMMDD"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    fpr_sel_bid: str
    """최우선매도호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    fpr_buy_bid: str
    """최우선매수호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pre_trde_rt: str
    """전일거래대비 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_tern_rt: str
    """거래회전율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_1bid: str
    """매도1호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    sel_2bid: str
    """매도2호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    sel_3bid: str
    """매도3호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    sel_4bid: str
    """매도4호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    sel_5bid: str
    """매도5호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    sel_6bid: str
    """매도6호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    sel_7bid: str
    """매도7호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    sel_8bid: str
    """매도8호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    sel_9bid: str
    """매도9호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    sel_10bid: str
    """매도10호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_1bid: str
    """매수1호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_2bid: str
    """매수2호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_3bid: str
    """매수3호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_4bid: str
    """매수4호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_5bid: str
    """매수5호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_6bid: str
    """매수6호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_7bid: str
    """매수7호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_8bid: str
    """매수8호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_9bid: str
    """매수9호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_10bid: str
    """매수10호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    sel_1bid_req: str
    """매도1호가잔량 — 단위: 1주"""
    sel_2bid_req: str
    """매도2호가잔량 — 단위: 1주"""
    sel_3bid_req: str
    """매도3호가잔량 — 단위: 1주"""
    sel_4bid_req: str
    """매도4호가잔량 — 단위: 1주"""
    sel_5bid_req: str
    """매도5호가잔량 — 단위: 1주"""
    sel_6bid_req: str
    """매도6호가잔량 — 단위: 1주"""
    sel_7bid_req: str
    """매도7호가잔량 — 단위: 1주"""
    sel_8bid_req: str
    """매도8호가잔량 — 단위: 1주"""
    sel_9bid_req: str
    """매도9호가잔량 — 단위: 1주"""
    sel_10bid_req: str
    """매도10호가잔량 — 단위: 1주"""
    buy_1bid_req: str
    """매수1호가잔량 — 단위: 1주"""
    buy_2bid_req: str
    """매수2호가잔량 — 단위: 1주"""
    buy_3bid_req: str
    """매수3호가잔량 — 단위: 1주"""
    buy_4bid_req: str
    """매수4호가잔량 — 단위: 1주"""
    buy_5bid_req: str
    """매수5호가잔량 — 단위: 1주"""
    buy_6bid_req: str
    """매수6호가잔량 — 단위: 1주"""
    buy_7bid_req: str
    """매수7호가잔량 — 단위: 1주"""
    buy_8bid_req: str
    """매수8호가잔량 — 단위: 1주"""
    buy_9bid_req: str
    """매수9호가잔량 — 단위: 1주"""
    buy_10bid_req: str
    """매수10호가잔량 — 단위: 1주"""
    sel_1bid_jub_pre: str
    """매도1호가직전대비"""
    sel_2bid_jub_pre: str
    """매도2호가직전대비"""
    sel_3bid_jub_pre: str
    """매도3호가직전대비"""
    sel_4bid_jub_pre: str
    """매도4호가직전대비"""
    sel_5bid_jub_pre: str
    """매도5호가직전대비"""
    sel_6bid_jub_pre: str
    """매도6호가직전대비"""
    sel_7bid_jub_pre: str
    """매도7호가직전대비"""
    sel_8bid_jub_pre: str
    """매도8호가직전대비"""
    sel_9bid_jub_pre: str
    """매도9호가직전대비"""
    sel_10bid_jub_pre: str
    """매도10호가직전대비"""
    buy_1th_pre_req_pre: str
    """매수1차선잔량대비"""
    buy_1bid_jub_pre: str
    """매수1호가직전대비"""
    buy_2bid_jub_pre: str
    """매수2호가직전대비"""
    buy_3bid_jub_pre: str
    """매수3호가직전대비"""
    buy_4bid_jub_pre: str
    """매수4호가직전대비"""
    buy_5bid_jub_pre: str
    """매수5호가직전대비"""
    buy_6bid_jub_pre: str
    """매수6호가직전대비"""
    buy_7bid_jub_pre: str
    """매수7호가직전대비"""
    buy_8bid_jub_pre: str
    """매수8호가직전대비"""
    buy_9bid_jub_pre: str
    """매수9호가직전대비"""
    buy_10bid_jub_pre: str
    """매수10호가직전대비"""
    tot_sel_req: str
    """총매도잔량 — 단위: 1주"""
    sel_bid_tot_req_jub_pre: str
    """매도호가총잔량직전대비"""
    tot_buy_req: str
    """총매수잔량 — 단위: 1주"""
    buy_bid_tot_req_jub_pre: str
    """매수호가총잔량직전대비"""
    netprps_req: str
    """순매수잔량 — 단위: 1주"""
    netslmt_req: str
    """순매도잔량 — 단위: 1주"""
    upl_pric: str
    """상한가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    base_pric: str
    """기준가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""


class USTradeDetailsItem(TypedDict, total=False):
    """usa20150 미국주식 상세 체결내역 — ``result_list`` 목록의 한 줄."""

    cur_prc: str
    """현재가, 종가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_qty: str
    """거래량 — 단위: 1주, 부호가 포함된 숫자"""
    cntr_tm: str
    """체결시간 — HHmmss"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""


class USTradeDetailsResponse(KiwoomResponse, total=False):
    """usa20150 미국주식 상세 체결내역 — ``api.us.market.trade_details()`` 응답."""

    result_list: list[USTradeDetailsItem]
    """결과리스트"""


class USDailyChartItem(TypedDict, total=False):
    """usa06012 미국주식 일 차트 — ``result_list`` 목록의 한 줄."""

    cur_prc: str
    """현재가(종가) — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """누적거래량"""
    acc_trde_prica: str
    """누적거래대금"""
    open_pric: str
    """시가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """고가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """저가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    dt: str
    """일자 — YYYYMMDD"""
    upd_stkpc_tp: str
    """수정주가구분"""
    upd_rt: str
    """수정비율"""


class USDailyChartResponse(KiwoomResponse, total=False):
    """usa06012 미국주식 일 차트 — ``api.us.chart.daily_chart()`` 응답."""

    result_list: list[USDailyChartItem]
    """결과리스트"""


class USMinuteChartItem(TypedDict, total=False):
    """usa06011 미국주식 분 차트 — ``result_list`` 목록의 한 줄."""

    cur_prc: str
    """현재가(종가) — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    trde_qty: str
    """거래량"""
    open_pric: str
    """시가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """고가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """저가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    cntr_tm: str
    """체결시간 — YYYYMMDDHHmmss"""
    bus_dt: str
    """영업일자 — YYYYMMDD"""
    upd_stkpc_tp: str
    """수정주가구분"""
    upd_rt: str
    """수정비율"""


class USMinuteChartResponse(KiwoomResponse, total=False):
    """usa06011 미국주식 분 차트 — ``api.us.chart.minute_chart()`` 응답."""

    result_list: list[USMinuteChartItem]
    """결과리스트"""


class USMonthlyChartItem(TypedDict, total=False):
    """usa06014 미국주식 월 차트 — ``result_list`` 목록의 한 줄."""

    cur_prc: str
    """현재가(종가) — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    acc_trde_qty: str
    """누적거래량"""
    acc_trde_prica: str
    """누적거래대금"""
    open_pric: str
    """시가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """고가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """저가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    dt: str
    """일자 — YYYYMMDD"""
    upd_stkpc_tp: str
    """수정주가구분"""
    upd_rt: str
    """수정비율"""


class USMonthlyChartResponse(KiwoomResponse, total=False):
    """usa06014 미국주식 월 차트 — ``api.us.chart.monthly_chart()`` 응답."""

    result_list: list[USMonthlyChartItem]
    """결과리스트"""


class USQuarterlyChartItem(TypedDict, total=False):
    """usa06016 미국주식 분기 차트 — ``result_list`` 목록의 한 줄."""

    cur_prc: str
    """현재가(종가) — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    acc_trde_qty: str
    """누적거래량"""
    acc_trde_prica: str
    """누적거래대금"""
    open_pric: str
    """시가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """고가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """저가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    dt: str
    """일자 — YYYYMMDD"""
    upd_stkpc_tp: str
    """수정주가구분"""
    upd_rt: str
    """수정비율"""


class USQuarterlyChartResponse(KiwoomResponse, total=False):
    """usa06016 미국주식 분기 차트 — ``api.us.chart.quarterly_chart()`` 응답."""

    result_list: list[USQuarterlyChartItem]
    """결과리스트"""


class USTickChartItem(TypedDict, total=False):
    """usa06010 미국주식 틱 차트 — ``result_list`` 목록의 한 줄."""

    cur_prc: str
    """현재가(종가)"""
    trde_qty: str
    """거래량"""
    open_pric: str
    """시가"""
    high_pric: str
    """고가"""
    low_pric: str
    """저가"""
    cntr_tm: str
    """체결시간"""
    bus_dt: str
    """영업일자"""
    upd_stkpc_tp: str
    """수정주가구분"""
    upd_rt: str
    """수정비율"""


class USTickChartResponse(KiwoomResponse, total=False):
    """usa06010 미국주식 틱 차트 — ``api.us.chart.tick_chart()`` 응답."""

    result_list: list[USTickChartItem]
    """결과리스트"""


class USWeeklyChartItem(TypedDict, total=False):
    """usa06013 미국주식 주 차트 — ``result_list`` 목록의 한 줄."""

    cur_prc: str
    """현재가(종가) — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    acc_trde_qty: str
    """누적거래량"""
    acc_trde_prica: str
    """누적거래대금"""
    open_pric: str
    """시가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """고가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """저가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    dt: str
    """일자 — YYYYMMDD"""
    upd_stkpc_tp: str
    """수정주가구분"""
    upd_rt: str
    """수정비율"""


class USWeeklyChartResponse(KiwoomResponse, total=False):
    """usa06013 미국주식 주 차트 — ``api.us.chart.weekly_chart()`` 응답."""

    result_list: list[USWeeklyChartItem]
    """결과리스트"""


class USYearlyChartItem(TypedDict, total=False):
    """usa06015 미국주식 년 차트 — ``result_list`` 목록의 한 줄."""

    cur_prc: str
    """현재가(종가) — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    acc_trde_qty: str
    """누적거래량"""
    acc_trde_prica: str
    """누적거래대금"""
    open_pric: str
    """시가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """고가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """저가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    dt: str
    """일자 — YYYYMMDD"""
    upd_stkpc_tp: str
    """수정주가구분"""
    upd_rt: str
    """수정비율"""


class USYearlyChartResponse(KiwoomResponse, total=False):
    """usa06015 미국주식 년 차트 — ``api.us.chart.yearly_chart()`` 응답."""

    result_list: list[USYearlyChartItem]
    """결과리스트"""


class USBuyOrderResponse(KiwoomResponse, total=False):
    """ust20000 미국주식 매수 주문 — ``api.us.order.buy_order()`` 응답."""

    stk_nm: str
    """종목명"""
    ord_no: str
    """주문번호 — 취소 혹은 정정 주문 시 사용"""
    fc_entra: str
    """외화예수금"""
    tdy_rebuy_useda: str
    """금일재매수사용금액"""
    pred_rebuy_useda: str
    """전일재매수사용금액"""
    trst_prof_ch: str
    """사용증거금"""


class USCancelOrderResponse(KiwoomResponse, total=False):
    """ust20003 미국주식 취소 주문 — ``api.us.order.cancel_order()`` 응답."""

    stk_nm: str
    """종목명"""
    ord_no: str
    """주문번호"""
    cncl_ord_qty: str
    """취소주문수량"""


class USModifyOrderResponse(KiwoomResponse, total=False):
    """ust20002 미국주식 정정 주문 — ``api.us.order.modify_order()`` 응답."""

    stk_nm: str
    """종목명"""
    ord_no: str
    """주문번호 — 취소 혹은 정정 주문 시 사용"""
    fc_entra: str
    """외화예수금"""
    tdy_rebuy_useda: str
    """금일재매수사용금액"""
    pred_rebuy_useda: str
    """전일재매수사용금액"""
    trst_prof_ch: str
    """사용증거금"""
    mdfy_ord_qty: str
    """정정주문수량"""


class USOrderableQuantityResponse(KiwoomResponse, total=False):
    """ust31490 미국주식 주문가능수량(종목/증거금률별) — ``api.us.order.orderable_quantity()``
    응답."""

    stk_profa_rt: str
    """종목증거금율"""
    profa_rt: str
    """계좌증거금율"""
    aplc_rt: str
    """적용증거금율"""
    krw_ord_rqst_yn: str
    """원화주문신청여부 — Y, N"""
    krw_ord_alowa_50: str
    """증거금50%종목 원화주문가능금액 — 소수점 둘째 자리까지 포맷된 숫자"""
    krw_ord_alowq_50: str
    """증거금50%종목 원화주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    ord_alowa_50: str
    """증거금50%종목 주문가능금액 — 소수점 둘째 자리까지 포맷된 숫자"""
    ord_alowq_50: str
    """증거금50%종목 주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    pred_rebuy_alowa_50: str
    """증거금50%종목 전일재사용금액 — 소수점 둘째 자리까지 포맷된 숫자"""
    tdy_rebuy_alowa_50: str
    """증거금50%종목 금일재사용금액 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    krw_ord_alowa_100: str
    """증거금100%종목원화주문가능금액 — 소수점 둘째 자리까지 포맷된 숫자"""
    krw_ord_alowq_100: str
    """증거금100%종목원화주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    ord_alowa_100: str
    """증거금100%종목 주문가능금액 — 소수점 둘째 자리까지 포맷된 숫자"""
    ord_alowq_100: str
    """증거금100%종목 주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    pred_rebuy_alowa_100: str
    """증거금100%종목 전일재사용금액 — 소수점 둘째 자리까지 포맷된 숫자"""
    tdy_rebuy_alowa_100: str
    """증거금100%종목 금일재사용금액 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    min_krw_ord_alowa: str
    """미수불가 원화주문가능금액 — 소수점 둘째 자리까지 포맷된 숫자"""
    min_krw_ord_alowq: str
    """미수불가 원화주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    min_ord_alowa: str
    """미수불가 주문가능금액 — 소수점 둘째 자리까지 포맷된 숫자"""
    min_ord_alowq: str
    """미수불가 주문가능수량 — 단위: 1주, 좌측 0-padding 처리된 12자리 숫자"""
    min_pred_rebuy_alowa: str
    """미수불가 전일재사용금액 — 소수점 둘째 자리까지 포맷된 숫자"""
    min_tdy_rebuy_alowa: str
    """미수불가 금일재사용금액 — 소수점 둘째 자리까지 포맷된 숫자"""
    krw_entra: str
    """원화예수금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    fc_entra: str
    """외화예수금 — 소수점 둘째 자리까지 포맷된 숫자"""
    fc_uncl_amt: str
    """외화미수금 — 소수점 둘째 자리까지 포맷된 숫자"""
    ord_alowa: str
    """주문가능현금 — 소수점 둘째 자리까지 포맷된 숫자"""
    krw_ord_set_amt: str
    """해외원화주문설정금 — 단위: 원, 좌측 0-padding 처리된 12자리 숫자"""
    krw_ord_evlt_amt: str
    """해외원화주문평가금 — 소수점 둘째 자리까지 포맷된 숫자"""
    crnc_code: str
    """통화"""


class USSellOrderResponse(KiwoomResponse, total=False):
    """ust20001 미국주식 매도 주문 — ``api.us.order.sell_order()`` 응답."""

    stk_nm: str
    """종목명"""
    ord_no: str
    """주문번호 — 취소 혹은 정정 주문 시 사용"""
    poss_qty: str
    """보유수량"""
    tdy_resel_usedq: str
    """금일재매도사용수량"""
    pred_resel_usedq: str
    """전일재매도사용수량"""


_USChangeVsHighLowItemKeys = TypedDict(
    "_USChangeVsHighLowItemKeys",
    {
        # 52주 최고가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자
        "52wk_hgst_pric": str,
        # 52주 최저가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자
        "52wk_lwst_pric": str,
    },
    total=False,
)


class USChangeVsHighLowItem(_USChangeVsHighLowItemKeys, total=False):
    """usa24110 미국주식 최고최저가대비 상승하락(주식/업종) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    oyr_hgst: str
    """연중최고가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    oyr_lwst: str
    """연중최저가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    hl_pre_sig: str
    """최저가/최고가 대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    hl_pre: str
    """최저가/최고가대비"""
    pre_flu_rt: str
    """대비등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    base_dt: str
    """최고/최저일시 — YYYYMMDD"""
    acc_trde_qty: str
    """누적거래량"""


class USChangeVsHighLowResponse(KiwoomResponse, total=False):
    """usa24110 미국주식 최고최저가대비 상승하락(주식/업종) —
    ``api.us.ranking.change_vs_high_low()`` 응답."""

    result_list: list[USChangeVsHighLowItem]
    """결과리스트"""


_USChangeVsHighLowEtfItemKeys = TypedDict(
    "_USChangeVsHighLowEtfItemKeys",
    {
        # 52주 최고가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자
        "52wk_hgst_pric": str,
        # 52주 최저가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자
        "52wk_lwst_pric": str,
    },
    total=False,
)


class USChangeVsHighLowEtfItem(_USChangeVsHighLowEtfItemKeys, total=False):
    """usa24111 미국주식 최고최저가대비 상승하락(ETF) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    oyr_hgst: str
    """연중최고가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    oyr_lwst: str
    """연중최저가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    hl_pre_sig: str
    """최저가/최고가 대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    hl_pre: str
    """최저가/최고가대비"""
    pre_flu_rt: str
    """대비등락율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    base_dt: str
    """최고/최저일시 — YYYYMMDD"""
    acc_trde_qty: str
    """누적거래량"""


class USChangeVsHighLowEtfResponse(KiwoomResponse, total=False):
    """usa24111 미국주식 최고최저가대비 상승하락(ETF) — ``api.us.ranking.change_vs_high_low_etf()``
    응답."""

    result_list: list[USChangeVsHighLowEtfItem]
    """결과리스트"""


class USConsecutiveRiseFallItem(TypedDict, total=False):
    """usa24160 미국주식 연속상승/하락 순위(주식/업종) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """누적거래량"""
    base_close_pric: str
    """기준일종가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    base_pre_rt: str
    """기준일대비율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    conti_dt: str
    """연속일수"""


class USConsecutiveRiseFallResponse(KiwoomResponse, total=False):
    """usa24160 미국주식 연속상승/하락 순위(주식/업종) — ``api.us.ranking.consecutive_rise_fall()``
    응답."""

    result_list: list[USConsecutiveRiseFallItem]
    """결과리스트"""


class USConsecutiveRiseFallEtfItem(TypedDict, total=False):
    """usa24161 미국주식 연속상승/하락 순위(ETF) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """누적거래량"""
    base_close_pric: str
    """기준일종가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    base_pre_rt: str
    """기준일대비율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    conti_dt: str
    """연속일수"""


class USConsecutiveRiseFallEtfResponse(KiwoomResponse, total=False):
    """usa24161 미국주식 연속상승/하락 순위(ETF) — ``api.us.ranking.consecutive_rise_fall_etf()``
    응답."""

    result_list: list[USConsecutiveRiseFallEtfItem]
    """결과리스트"""


class USConsecutiveRiseFallWatchlistItem(TypedDict, total=False):
    """usa24162 미국주식 연속상승/하락 순위(관심종목) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """누적거래량"""
    base_close_pric: str
    """기준일종가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    base_pre_rt: str
    """기준일대비율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    conti_dt: str
    """연속일수"""


class USConsecutiveRiseFallWatchlistResponse(KiwoomResponse, total=False):
    """usa24162 미국주식 연속상승/하락 순위(관심종목) —
    ``api.us.ranking.consecutive_rise_fall_watchlist()`` 응답."""

    result_list: list[USConsecutiveRiseFallWatchlistItem]
    """결과리스트"""


class USKiwoomTopTradedItem(TypedDict, total=False):
    """usa20880 키움 거래 상위 종목(미국주식) — ``result_list`` 목록의 한 줄."""

    stex_tp: str
    """거래소구분"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    kw_high_rank: str
    """키움상위순위"""
    kw_high_rank_sig: str
    """키움상위순위등락부호 — 0:신규,1:상승,2:하락,3:동일"""
    kw_high_rank_hl: str
    """키움상위 순위등락폭"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class USKiwoomTopTradedResponse(KiwoomResponse, total=False):
    """usa20880 키움 거래 상위 종목(미국주식) — ``api.us.ranking.kiwoom_top_traded()`` 응답."""

    result_list: list[USKiwoomTopTradedItem]
    """결과리스트"""


class USKiwoomTopTradedEtfItem(TypedDict, total=False):
    """usa20881 키움 거래 상위 종목(미국 ETF) — ``result_list`` 목록의 한 줄."""

    stex_tp: str
    """거래소구분"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    kw_high_rank: str
    """키움상위순위"""
    kw_high_rank_sig: str
    """키움상위순위등락부호 — 0:신규,1:상승,2:하락,3:동일"""
    kw_high_rank_hl: str
    """키움상위 순위등락폭"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class USKiwoomTopTradedEtfResponse(KiwoomResponse, total=False):
    """usa20881 키움 거래 상위 종목(미국 ETF) — ``api.us.ranking.kiwoom_top_traded_etf()`` 응답."""

    result_list: list[USKiwoomTopTradedEtfItem]
    """결과리스트"""


class USRealtimeLookupRankItem(TypedDict, total=False):
    """usa01980 미국주식 실시간 종목 조회 순위 — ``result_list`` 목록의 한 줄."""

    rank: str
    """종목순위"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    sign: str
    """등락부호 — +: 상승, -:하락, '': 보합"""
    chg_val: str
    """직전대비 순위변화값"""
    curr_pric: str
    """현재가 — 소수점 넷째 자리까지 포맷된 숫자"""
    sign_for_gjga: str
    """기준가대비 부호 — +: 상승, -:하락, '': 보합"""
    diff_rate_for_gjga: str
    """기준가대비 등락률 — 단위: %, 소수점 넷째 자리까지 포맷된 백분율"""
    sign_for_prev: str
    """직전기준대비 부호 — +: 상승, -:하락, '': 보합"""
    diff_rate_for_prev: str
    """직전기준대비 등락률 — 단위: %, 소수점 넷째 자리까지 포맷된 백분율"""
    stex_tp: str
    """거래소구분 — ND:NASDAQ,NY:NYSE,NA:AMEX"""


class USRealtimeLookupRankResponse(KiwoomResponse, total=False):
    """usa01980 미국주식 실시간 종목 조회 순위 — ``api.us.ranking.realtime_lookup_rank()`` 응답."""

    base_date: str
    """기준날짜 — YYYYMMDD"""
    base_time: str
    """기준시간 — HHmmss"""
    result_list: list[USRealtimeLookupRankItem]
    """결과리스트"""


class USRiseFallOnDateItem(TypedDict, total=False):
    """usa24120 미국주식 특정일자 상승/하락 (주식/업종) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    base_dt: str
    """기준일자 — YYYYMMDD"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""
    trde_prica: str
    """누적거래대금"""
    open_pric: str
    """시가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """고가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """저가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 소수점 다섯째 자리까지 포맷된 백분율"""


class USRiseFallOnDateResponse(KiwoomResponse, total=False):
    """usa24120 미국주식 특정일자 상승/하락 (주식/업종) — ``api.us.ranking.rise_fall_on_date()``
    응답."""

    result_list: list[USRiseFallOnDateItem]
    """결과리스트"""


class USRiseFallOnDateEtfItem(TypedDict, total=False):
    """usa24121 미국주식 특정일자 상승/하락(ETF) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    base_dt: str
    """기준일자 — YYYYMMDD"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""
    trde_prica: str
    """누적거래대금"""
    open_pric: str
    """시가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """고가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """저가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 소수점 다섯째 자리까지 포맷된 백분율"""


class USRiseFallOnDateEtfResponse(KiwoomResponse, total=False):
    """usa24121 미국주식 특정일자 상승/하락(ETF) — ``api.us.ranking.rise_fall_on_date_etf()``
    응답."""

    result_list: list[USRiseFallOnDateEtfItem]
    """결과리스트"""


class USTopChangeVsOpenItem(TypedDict, total=False):
    """usa20920 미국주식 시가대비 등락률상위(주식/업종) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    high_pric: str
    """고가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """저가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    open_pric_pre: str
    """시가대비 등락률 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""
    cntr_tm: str
    """체결시간 — HH:mm"""
    open_pric: str
    """시가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""


class USTopChangeVsOpenResponse(KiwoomResponse, total=False):
    """usa20920 미국주식 시가대비 등락률상위(주식/업종) — ``api.us.ranking.top_change_vs_open()``
    응답."""

    result_list: list[USTopChangeVsOpenItem]
    """결과리스트"""


class USTopChangeVsOpenEtfItem(TypedDict, total=False):
    """usa20921 미국주식 시가대비 등락률상위(ETF) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    high_pric: str
    """고가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """저가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    open_pric_pre: str
    """시가대비 등락률 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""
    cntr_tm: str
    """체결시간 — HH:mm"""
    open_pric: str
    """시가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""


class USTopChangeVsOpenEtfResponse(KiwoomResponse, total=False):
    """usa20921 미국주식 시가대비 등락률상위(ETF) — ``api.us.ranking.top_change_vs_open_etf()``
    응답."""

    result_list: list[USTopChangeVsOpenEtfItem]
    """결과리스트"""


class USTopChangeVsOpenWatchlistItem(TypedDict, total=False):
    """usa20922 미국주식 시가대비 등락률상위(관심종목) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    low_pric: str
    """저가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """고가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    open_pric_pre: str
    """시가대비 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""
    cntr_tm: str
    """시간 — HH:mm"""
    open_pric: str
    """시가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""


class USTopChangeVsOpenWatchlistResponse(KiwoomResponse, total=False):
    """usa20922 미국주식 시가대비 등락률상위(관심종목) —
    ``api.us.ranking.top_change_vs_open_watchlist()`` 응답."""

    result_list: list[USTopChangeVsOpenWatchlistItem]
    """결과리스트"""


class USTopChangeVsPrevCloseItem(TypedDict, total=False):
    """usa20910 미국주식 전일대비 등락률상위(주식/업종) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_req: str
    """매도잔량 — 단위: 1주"""
    buy_req: str
    """매수잔량 — 단위: 1주"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    cnt: str
    """횟수"""


class USTopChangeVsPrevCloseResponse(KiwoomResponse, total=False):
    """usa20910 미국주식 전일대비 등락률상위(주식/업종) —
    ``api.us.ranking.top_change_vs_prev_close()`` 응답."""

    result_list: list[USTopChangeVsPrevCloseItem]
    """결과리스트"""


class USTopChangeVsPrevCloseEtfItem(TypedDict, total=False):
    """usa20911 미국주식 전일대비 등락률상위(ETF) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    sel_req: str
    """매도잔량 — 단위: 1주"""
    buy_req: str
    """매수잔량 — 단위: 1주"""
    trde_qty: str
    """거래량 — 단위: 1주"""
    cnt: str
    """횟수"""


class USTopChangeVsPrevCloseEtfResponse(KiwoomResponse, total=False):
    """usa20911 미국주식 전일대비 등락률상위(ETF) —
    ``api.us.ranking.top_change_vs_prev_close_etf()`` 응답."""

    result_list: list[USTopChangeVsPrevCloseEtfItem]
    """결과리스트"""


class USTopCumulativeChangeItem(TypedDict, total=False):
    """usa20940 미국주식 누적 등락률 상위(주식/업종) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""
    hgst_pric: str
    """최고가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    stk_high_dt: str
    """종목최고일자 — YYYYMMDD"""
    lwst_pric: str
    """최저가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    stk_low_dt: str
    """종목최저일자 — YYYYMMDD"""
    acc_flu_rt: str
    """누적등락률 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    acc_flu_amt: str
    """누적등락폭 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""


class USTopCumulativeChangeResponse(KiwoomResponse, total=False):
    """usa20940 미국주식 누적 등락률 상위(주식/업종) — ``api.us.ranking.top_cumulative_change()``
    응답."""

    result_list: list[USTopCumulativeChangeItem]
    """결과리스트"""


class USTopCumulativeChangeEtfItem(TypedDict, total=False):
    """usa20941 미국주식 누적 등락률 상위(ETF) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""
    hgst_pric: str
    """최고가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    stk_high_dt: str
    """종목최고일자 — YYYYMMDD"""
    lwst_pric: str
    """최저가 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""
    stk_low_dt: str
    """종목최저일자 — YYYYMMDD"""
    acc_flu_rt: str
    """누적등락률 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    acc_flu_amt: str
    """누적등락폭 — 단위: USD, 소수점 넷째 자리까지 포맷된 숫자"""


class USTopCumulativeChangeEtfResponse(KiwoomResponse, total=False):
    """usa20941 미국주식 누적 등락률 상위(ETF) — ``api.us.ranking.top_cumulative_change_etf()``
    응답."""

    result_list: list[USTopCumulativeChangeEtfItem]
    """결과리스트"""


class USTopDaySessionDisparityItem(TypedDict, total=False):
    """usa24290 미국주식 주간거래 괴리율 상위(주식/업종) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    reg_close_pric: str
    """정규장종가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    reg_pre_sig: str
    """정규장대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    reg_pre: str
    """정규장대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    dispty_rt: str
    """괴리율"""
    cntr_tm: str
    """체결시간"""
    cntr_str: str
    """체결강도"""
    cnt: str
    """횟수"""


class USTopDaySessionDisparityResponse(KiwoomResponse, total=False):
    """usa24290 미국주식 주간거래 괴리율 상위(주식/업종) —
    ``api.us.ranking.top_day_session_disparity()`` 응답."""

    result_list: list[USTopDaySessionDisparityItem]
    """결과리스트"""


class USTopDaySessionDisparityEtfItem(TypedDict, total=False):
    """usa24291 미국주식 주간거래 괴리율 상위(ETF) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    reg_close_pric: str
    """정규장종가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    reg_pre_sig: str
    """정규장대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    reg_pre: str
    """정규장대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    sel_bid: str
    """매도호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_bid: str
    """매수호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    dispty_rt: str
    """괴리율"""
    cntr_tm: str
    """체결시간"""
    cntr_str: str
    """체결강도"""
    cnt: str
    """횟수"""
    sel_req: str
    """매도잔량 — 단위: 1주"""
    buy_req: str
    """매수잔량 — 단위: 1주"""


class USTopDaySessionDisparityEtfResponse(KiwoomResponse, total=False):
    """usa24291 미국주식 주간거래 괴리율 상위(ETF) —
    ``api.us.ranking.top_day_session_disparity_etf()`` 응답."""

    result_list: list[USTopDaySessionDisparityEtfItem]
    """결과리스트"""


class USTopMarketCapItem(TypedDict, total=False):
    """usa20550 미국주식 시가총액상위(주식/업종) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — ND:NASDAQ,NY:NYSE,NA:AMEX"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    mac: str
    """시가총액 — 단위: 천USD"""
    trde_pre_rt: str
    """거래대비율 — 소수점 둘째 자리까지 포맷된 숫자"""
    mac_wght: str
    """시가총액비 — 소수점 둘째 자리까지 포맷된 숫자"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""


class USTopMarketCapResponse(KiwoomResponse, total=False):
    """usa20550 미국주식 시가총액상위(주식/업종) — ``api.us.ranking.top_market_cap()`` 응답."""

    result_list: list[USTopMarketCapItem]
    """결과리스트"""


class USTopMarketCapEtfItem(TypedDict, total=False):
    """usa20551 미국주식 시가총액상위(ETF) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — ND:NASDAQ,NY:NYSE,NA:AMEX"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    mac: str
    """시가총액 — 단위: 천USD"""
    trde_pre_rt: str
    """거래대비율 — 소수점 둘째 자리까지 포맷된 숫자"""
    mac_wght: str
    """시가총액비 — 소수점 둘째 자리까지 포맷된 숫자"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""


class USTopMarketCapEtfResponse(KiwoomResponse, total=False):
    """usa20551 미국주식 시가총액상위(ETF) — ``api.us.ranking.top_market_cap_etf()`` 응답."""

    result_list: list[USTopMarketCapEtfItem]
    """결과리스트"""


class USTopOrderBookRemainingItem(TypedDict, total=False):
    """usa24200 미국주식 호가잔량상위(주식/업종) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""
    tot_sel_req: str
    """매도호가총잔량 — 단위: 1주"""
    tot_buy_req: str
    """매수호가총잔량 — 단위: 1주"""
    buy_req: str
    """순매수잔량 — 순매수잔량/매수비율 검색일 경우"""
    buy_rt: str
    """매수비율 — 소수점 제거 된 100배 값으로 제공 예) "2658"는 26.58를 의미합니다."""
    sel_req: str
    """순매도잔량 — 순매도잔량/매도비율 검색일 경우"""
    sel_rt: str
    """매도비율 — 소수점 제거 된 100배 값으로 제공 예) "2658"는 26.58를 의미합니다."""
    cntr_tm: str
    """시간 — HH:mm"""


class USTopOrderBookRemainingResponse(KiwoomResponse, total=False):
    """usa24200 미국주식 호가잔량상위(주식/업종) — ``api.us.ranking.top_order_book_remaining()``
    응답."""

    result_list: list[USTopOrderBookRemainingItem]
    """결과리스트"""


class USTopOrderBookRemainingEtfItem(TypedDict, total=False):
    """usa24201 미국주식 호가잔량상위(ETF) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""
    tot_sel_req: str
    """매도호가총잔량 — 단위: 1주"""
    tot_buy_req: str
    """매수호가총잔량 — 단위: 1주"""
    buy_req: str
    """순매수잔량 — 순매수잔량/매수비율 검색일 경우"""
    buy_rt: str
    """매수비율 — 소수점 제거 된 100배 값으로 제공 예) "2658"는 26.58를 의미합니다."""
    sel_req: str
    """순매도잔량 — 순매도잔량/매도비율 검색일 경우"""
    sel_rt: str
    """매도비율 — 소수점 제거 된 100배 값으로 제공 예) "2658"는 26.58를 의미합니다."""
    cntr_tm: str
    """시간 — HH:mm"""


class USTopOrderBookRemainingEtfResponse(KiwoomResponse, total=False):
    """usa24201 미국주식 호가잔량상위(ETF) — ``api.us.ranking.top_order_book_remaining_etf()``
    응답."""

    result_list: list[USTopOrderBookRemainingEtfItem]
    """결과리스트"""


class USTopPeriodChangeItem(TypedDict, total=False):
    """usa20510 미국주식 기간별 등락률상위(주식/업종) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    stex_tp: str
    """거래소구분 — ND:NASDAQ,NY:NYSE,NA:AMEX"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    stdt_base_pric: str
    """시작일기준가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    endt_base_pric: str
    """종료일기준가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    stdt_trde_qty: str
    """시작일거래량 — 단위: 1주"""
    endt_trde_qty: str
    """종료일거래량 — 단위: 1주"""


class USTopPeriodChangeResponse(KiwoomResponse, total=False):
    """usa20510 미국주식 기간별 등락률상위(주식/업종) — ``api.us.ranking.top_period_change()``
    응답."""

    result_list: list[USTopPeriodChangeItem]
    """결과리스트"""


class USTopPeriodChangeEtfItem(TypedDict, total=False):
    """usa20511 미국주식 기간별 등락률상위(ETF) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    stex_tp: str
    """거래소구분"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    stdt_base_pric: str
    """시작일기준가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    endt_base_pric: str
    """종료일기준가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    stdt_trde_qty: str
    """시작일거래량 — 단위: 1주"""
    endt_trde_qty: str
    """종료일거래량 — 단위: 1주"""


class USTopPeriodChangeEtfResponse(KiwoomResponse, total=False):
    """usa20511 미국주식 기간별 등락률상위(ETF) — ``api.us.ranking.top_period_change_etf()``
    응답."""

    result_list: list[USTopPeriodChangeEtfItem]
    """결과리스트"""


class USTopPeriodChangeWatchlistItem(TypedDict, total=False):
    """usa20512 미국주식 기간별 등락률상위(관심종목) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    stex_tp: str
    """거래소구분 — ND:NASDAQ,NY:NYSE,NA:AMEX"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    stdt_base_pric: str
    """시작일기준가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    endt_base_pric: str
    """종료일기준가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    stdt_trde_qty: str
    """시작일거래량 — 단위: 1주"""
    endt_trde_qty: str
    """종료일거래량 — 단위: 1주"""


class USTopPeriodChangeWatchlistResponse(KiwoomResponse, total=False):
    """usa20512 미국주식 기간별 등락률상위(관심종목) —
    ``api.us.ranking.top_period_change_watchlist()`` 응답."""

    result_list: list[USTopPeriodChangeWatchlistItem]
    """결과리스트"""


class USTopPrevDayTradingItem(TypedDict, total=False):
    """usa20960 미국주식 전일 거래상위(주식/업종) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_rt: str
    """전일비 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """당일거래량 — 단위: 1주"""


class USTopPrevDayTradingResponse(KiwoomResponse, total=False):
    """usa20960 미국주식 전일 거래상위(주식/업종) — ``api.us.ranking.top_prev_day_trading()``
    응답."""

    result_list: list[USTopPrevDayTradingItem]
    """결과리스트"""


class USTopPrevDayTradingEtfItem(TypedDict, total=False):
    """usa20961 미국주식 전일 거래상위(ETF) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_rt: str
    """전일비 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """당일거래량 — 단위: 1주"""


class USTopPrevDayTradingEtfResponse(KiwoomResponse, total=False):
    """usa20961 미국주식 전일 거래상위(ETF) — ``api.us.ranking.top_prev_day_trading_etf()`` 응답."""

    result_list: list[USTopPrevDayTradingEtfItem]
    """결과리스트"""


class USTopTradeValueTodayItem(TypedDict, total=False):
    """usa20540 미국주식 당일 거래대금 상위(주식/업종) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    stex_tp: str
    """거래소 구분 — ND:NASDAQ,NY:NYSE,NA:AMEX"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""
    pred_trde_qty: str
    """전일거래량 — 단위: 1주"""
    trde_prica: str
    """거래대금 — 단위: 천USD"""


class USTopTradeValueTodayResponse(KiwoomResponse, total=False):
    """usa20540 미국주식 당일 거래대금 상위(주식/업종) — ``api.us.ranking.top_trade_value_today()``
    응답."""

    result_list: list[USTopTradeValueTodayItem]
    """결과리스트"""


class USTopTradeValueTodayEtfItem(TypedDict, total=False):
    """usa20541 미국주식 당일 거래대금 상위(ETF) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    stex_tp: str
    """거래소 구분"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""
    pred_trde_qty: str
    """전일거래량 — 단위: 1주"""
    trde_prica: str
    """거래대금 — 단위: 천USD"""


class USTopTradeValueTodayEtfResponse(KiwoomResponse, total=False):
    """usa20541 미국주식 당일 거래대금 상위(ETF) — ``api.us.ranking.top_trade_value_today_etf()``
    응답."""

    result_list: list[USTopTradeValueTodayEtfItem]
    """결과리스트"""


_USTopTurnoverItemKeys = TypedDict(
    "_USTopTurnoverItemKeys",
    {
        # 2일 평균 회전율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율
        "2d_avg_tern_rt": str,
        # 10일 평균 회전율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율
        "10d_avg_tern_rt": str,
        # 20일 평균 회전율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율
        "20d_avg_tern_rt": str,
    },
    total=False,
)


class USTopTurnoverItem(_USTopTurnoverItemKeys, total=False):
    """usa24150 미국주식 회전율 상위(주식/업종) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_tern_rt: str
    """거래회전율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class USTopTurnoverResponse(KiwoomResponse, total=False):
    """usa24150 미국주식 회전율 상위(주식/업종) — ``api.us.ranking.top_turnover()`` 응답."""

    result_list: list[USTopTurnoverItem]
    """결과리스트"""


_USTopTurnoverEtfItemKeys = TypedDict(
    "_USTopTurnoverEtfItemKeys",
    {
        # 2일 평균 회전율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율
        "2d_avg_tern_rt": str,
        # 10일 평균 회전율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율
        "10d_avg_tern_rt": str,
        # 20일 평균 회전율 — 단위: %, 소수점 둘째 자리까지 포맷된 백분율
        "20d_avg_tern_rt": str,
    },
    total=False,
)


class USTopTurnoverEtfItem(_USTopTurnoverEtfItemKeys, total=False):
    """usa24151 미국주식 회전율 상위(ETF) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    mgn_type: str
    """증거금률"""
    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_tern_rt: str
    """거래회전율 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class USTopTurnoverEtfResponse(KiwoomResponse, total=False):
    """usa24151 미국주식 회전율 상위(ETF) — ``api.us.ranking.top_turnover_etf()`` 응답."""

    result_list: list[USTopTurnoverEtfItem]
    """결과리스트"""


class USTopVolumeTodayItem(TypedDict, total=False):
    """usa20530 미국주식 당일 거래량 상위(주식/업종) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    stex_tp: str
    """거래소구분 — ND:NASDAQ,NY:NYSE,NA:AMEX"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""
    pred_rt: str
    """전일비 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_prica: str
    """거래대금 — 단위: 천USD"""


class USTopVolumeTodayResponse(KiwoomResponse, total=False):
    """usa20530 미국주식 당일 거래량 상위(주식/업종) — ``api.us.ranking.top_volume_today()``
    응답."""

    result_list: list[USTopVolumeTodayItem]
    """결과리스트"""


class USTopVolumeTodayEtfItem(TypedDict, total=False):
    """usa20531 미국주식 당일 거래량 상위(ETF) — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    stex_tp: str
    """거래소구분 — ND:NASDAQ,NY:NYSE,NA:AMEX"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량 — 단위: 1주"""
    pred_rt: str
    """전일비 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    trde_prica: str
    """거래대금 — 단위: 천USD"""


class USTopVolumeTodayEtfResponse(KiwoomResponse, total=False):
    """usa20531 미국주식 당일 거래량 상위(ETF) — ``api.us.ranking.top_volume_today_etf()`` 응답."""

    result_list: list[USTopVolumeTodayEtfItem]
    """결과리스트"""


class USTopWatchlistRegistrationsItem(TypedDict, total=False):
    """usa01990 미국주식 관심종목 등록 상위 — ``result_list`` 목록의 한 줄."""

    rank: str
    """순위"""
    rank_flu_sig: str
    """순위등락부호 — +:상승, -:하락, 0:순위변동없음 , N:신규진입"""
    rank_flu: str
    """순위등락폭 — 부호가 포함된 숫자"""
    stex_tp: str
    """거래소구분 — ND:NASDAQ,NY:NYSE,NA:AMEX"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일거래량대비 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""


class USTopWatchlistRegistrationsResponse(KiwoomResponse, total=False):
    """usa01990 미국주식 관심종목 등록 상위 — ``api.us.ranking.top_watchlist_registrations()``
    응답."""

    result_list: list[USTopWatchlistRegistrationsItem]
    """결과리스트"""


class USSectorPeriodReturnItem(TypedDict, total=False):
    """usa23000 미국주식 업종별 기간별 수익률 조회 — ``result_list`` 목록의 한 줄."""

    inds_cd: str
    """업종코드"""
    inds_nm: str
    """업종명"""
    perf_1d: str
    """1일 수익률 — 소수점 둘째 자리까지 포맷된 숫자"""
    perf_5d: str
    """5일 수익률 — 소수점 둘째 자리까지 포맷된 숫자"""
    perf_1m: str
    """1개월 수익률 — 소수점 둘째 자리까지 포맷된 숫자"""
    perf_3m: str
    """3개월 수익률 — 소수점 둘째 자리까지 포맷된 숫자"""
    perf_6m: str
    """6개월 수익률 — 소수점 둘째 자리까지 포맷된 숫자"""
    perf_ytd: str
    """연중 수익률 — 소수점 둘째 자리까지 포맷된 숫자"""
    perf_1y: str
    """1년 수익률 — 소수점 둘째 자리까지 포맷된 숫자"""


class USSectorPeriodReturnResponse(KiwoomResponse, total=False):
    """usa23000 미국주식 업종별 기간별 수익률 조회 — ``api.us.sector.sector_period_return()``
    응답."""

    result_list: list[USSectorPeriodReturnItem]
    """결과리스트"""


class USSectorTopBottomChangeItem(TypedDict, total=False):
    """usa23100 미국주식 업종별 등락률 상위/하위 조회 — ``result_list`` 목록의 한 줄."""

    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """한글종목명"""
    stk_enm: str
    """영문종목명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """거래량"""
    sel_bid: str
    """매도호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    buy_bid: str
    """매수호가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    open_pric: str
    """시가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    high_pric: str
    """고가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    low_pric: str
    """저가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    cntr_tm: str
    """시간 — HH:mm"""


class USSectorTopBottomChangeResponse(KiwoomResponse, total=False):
    """usa23100 미국주식 업종별 등락률 상위/하위 조회 — ``api.us.sector.sector_top_bottom_change()``
    응답."""

    result_list: list[USSectorTopBottomChangeItem]
    """결과리스트"""


class USResearchItem(TypedDict, total=False):
    """usa24300 미국주식 리서치(미국주식/ETF) — ``result_list`` 목록의 한 줄."""

    stex_tp: str
    """거래소구분 — NA: AMEX, ND: NASDAQ, NY: NYSE"""
    stk_cd: str
    """종목코드"""
    stk_nm: str
    """종목명"""
    stk_enm: str
    """종목영문명"""
    cur_prc: str
    """현재가 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    pred_pre_sig: str
    """전일대비기호 — 1: 상한가, 2:상승, 3:보합, 4:하한가, 5:하락"""
    pred_pre: str
    """전일대비 — 단위: USD, 부호 포함 소수점 넷째 자리까지 포맷된 숫자"""
    flu_rt: str
    """등락률 — 단위: %, 부호 포함 소수점 둘째 자리까지 포맷된 백분율"""
    acc_trde_qty: str
    """누적거래량"""


class USResearchResponse(KiwoomResponse, total=False):
    """usa24300 미국주식 리서치(미국주식/ETF) — ``api.us.investment_info.research()`` 응답."""

    result_list: list[USResearchItem]
    """결과리스트"""


class USGroupDetailItem(TypedDict, total=False):
    """usa20201 미국주식 관심종목 그룹 상세 조회 — ``nofj`` 목록의 한 줄."""

    cod2: str
    """종목코드"""
    bgb: str
    """북마크 구분"""
    bgb_clr: str
    """북마크 컬러"""
    stex_tp: str
    """거래소구분 — ND:NASDAQ,NY:NYSE,NA:AMEX"""


class USGroupDetailResponse(KiwoomResponse, total=False):
    """usa20201 미국주식 관심종목 그룹 상세 조회 — ``api.us.watchlist.group_detail()`` 응답."""

    rtcd: str
    """처리 결과 — S:성공 F:실패"""
    nofj: list[USGroupDetailItem]
    """종목 갯수"""


class USGroupListItem(TypedDict, total=False):
    """usa20200 미국주식 관심종목 그룹 리스트 조회 — ``nofi`` 목록의 한 줄."""

    gcod: str
    """그룹코드"""
    name: str
    """그룹명"""


class USGroupListResponse(KiwoomResponse, total=False):
    """usa20200 미국주식 관심종목 그룹 리스트 조회 — ``api.us.watchlist.group_list()`` 응답."""

    rtcd: str
    """처리결과 — S:성공 F:실패"""
    nofi: list[USGroupListItem]
    """그룹갯수"""


class USEstimatedExchangeAmountResponse(KiwoomResponse, total=False):
    """ust31300 환전 예상 금액 조회 — ``api.us.currency_exchange.estimated_exchange_amount()``
    응답."""

    sell_aplc_exrt: str
    """매도적용환율 — 소수점 둘째 자리까지 포맷된 숫자"""
    buy_aplc_exrt: str
    """매수적용환율 — 소수점 둘째 자리까지 포맷된 숫자"""
    aplc_exrt: str
    """적용환율 — 소수점 여섯째 자리까지 포맷된 숫자"""
    sell_crnc_entra_nowrm: str
    """매도통화예수금금잔 — 소수점 둘째 자리까지 포맷된 숫자"""
    sell_crnc_ch_uncla_nowrm: str
    """매도통화현금미수금금잔 — 소수점 둘째 자리까지 포맷된 숫자"""
    sell_crnc_etc_loana_nowrm: str
    """매도통화기타대여금금잔 — 소수점 둘째 자리까지 포맷된 숫자"""
    sell_crnc_exmn_alow_amt: str
    """매도통화환전가능금액 — 소수점 둘째 자리까지 포맷된 숫자"""
    buy_crnc_entra_nowrm: str
    """매수통화예수금금잔 — 소수점 둘째 자리까지 포맷된 숫자"""
    buy_crnc_ch_uncla_nowrm: str
    """매수통화현금미수금금잔 — 소수점 둘째 자리까지 포맷된 숫자"""
    buy_crnc_etc_loana_nowrm: str
    """매수통화기타대여금금잔 — 소수점 둘째 자리까지 포맷된 숫자"""
    buy_crnc_exmn_alow_amt: str
    """매수통화환전가능금액 — 소수점 둘째 자리까지 포맷된 숫자"""
    krw_uncl_amt: str
    """원화미수금액 — 단위: 원, 좌측 0-padding 처리된 15자리 숫자"""
    sell_expc_amt: str
    """매도예상금액 — 소수점 둘째 자리까지 포맷된 숫자"""
    buy_expc_amt: str
    """매수예상금액 — 소수점 둘째 자리까지 포맷된 숫자"""


class USExchangeRateResponse(KiwoomResponse, total=False):
    """ust31301 환율 조회 — ``api.us.currency_exchange.exchange_rate()`` 응답."""

    sell_aplc_exrt: str
    """매도적용환율 — 소수점 둘째 자리까지 포맷된 숫자"""
    buy_aplc_exrt: str
    """매수적용환율 — 소수점 둘째 자리까지 포맷된 숫자"""
    aplc_exrt: str
    """적용환율 — 실제 환전에 적용되는 환율입니다. 다만, 환전시점 시 환율 변동으로 인해 조회 환율과
    적용 환율이 다를 수 있으며 환전 신청 전 꼭 환율을 확인해주시기 바랍니다"""
    exrt_tp_nm: str
    """환율구분명"""
    spcl_bf_exrt: str
    """우대율 적용 전 환율 — 환율 우대율을 적용하기 전 환율 입니다. 실제 환전은 aplc_exrt
    (적용환율)로 진행됩니다"""
    exrt_spcl_rt: str
    """환율우대율"""


class USRequestExchangeResponse(KiwoomResponse, total=False):
    """ust31302 환전 신청 — ``api.us.currency_exchange.request_exchange()`` 응답."""

    sell_aplc_exrt: str
    """매도적용환율"""
    buy_aplc_exrt: str
    """매수적용환율"""
    aplc_exrt: str
    """적용환율"""
    entra_prerm: str
    """예수금전잔"""
    ch_uncla_prerm: str
    """현금미수금전잔"""
    etc_loana_prerm: str
    """기타대여금전잔"""
    entra_nowrm: str
    """예수금금잔"""
    ch_uncla_nowrm: str
    """현금미수금금잔"""
    etc_loana_nowrm: str
    """기타대여금금잔"""
    krw_exmn_alow_amt: str
    """원화환전가능금액"""
    ch_uncl_rpym_amt: str
    """현금미수변제금"""
    ch_uncl_dlfe: str
    """현금미수연체료"""
    etc_loan_npay_rpym_amt: str
    """기타대여미납변제금"""
    etc_loan_npay_dlfe: str
    """기타대여미납연체료"""
    fc_entra_prerm: str
    """외화예수금전잔"""
    fc_ch_uncla_prerm: str
    """외화현금미수금전잔"""
    fc_etc_loana_prerm: str
    """외화기타대여금전잔"""
    fc_entra_nowrm: str
    """외화예수금금잔"""
    fc_ch_uncla_nowrm: str
    """외화현금미수금금잔"""
    fc_etc_loana_nowrm: str
    """외화기타대여금금잔"""
    fc_exmn_alow_amt: str
    """외화환전가능금액"""
    fc_ch_uncl_rpym_amt: str
    """외화현금미수변제금"""
    fc_ch_uncl_dlfe: str
    """외화현금미수연체료"""
    fc_etc_loan_npay_rpym_amt: str
    """외화기타대여미납변제금"""
    fc_etc_loan_npay_dlfe: str
    """외화기타대여미납연체료"""
    krw_exmn_amt: str
    """원화환전금액"""
    sell_fc_amt: str
    """매도외화금액"""
    buy_fc_amt: str
    """매수외화금액"""


__all__ = [
    "AccountEvaluationItem",
    "AccountEvaluationResponse",
    "AccountNumberInquiryResponse",
    "AccountReturnRateItem",
    "AccountReturnRateResponse",
    "AfterHoursChangeRateRankItem",
    "AfterHoursChangeRateRankResponse",
    "AfterHoursInvestorTradingItem",
    "AfterHoursInvestorTradingResponse",
    "AfterHoursSinglePriceResponse",
    "AllIndustryIndexItem",
    "AllIndustryIndexResponse",
    "BasicStockInfoResponse",
    "BrokerRankingByStockItem",
    "BrokerRankingByStockResponse",
    "BrokerStockTradingTrendItem",
    "BrokerStockTradingTrendResponse",
    "BuyOrderResponse",
    "CancelOrderResponse",
    "ChangeRateRankingItem",
    "ChangeRateRankingResponse",
    "ChangeRateVsOpeningItem",
    "ChangeRateVsOpeningResponse",
    "ComprehensiveTransactionHistoryItem",
    "ComprehensiveTransactionHistoryResponse",
    "ConditionSearchItem",
    "ConditionSearchResponse",
    "ConsecutiveTradingStatusItem",
    "ConsecutiveTradingStatusResponse",
    "CreditTradingTrendItem",
    "CreditTradingTrendResponse",
    "CumulativeProgramTradingItem",
    "CumulativeProgramTradingResponse",
    "DailyBalanceReturnRateItem",
    "DailyBalanceReturnRateResponse",
    "DailyEstimatedDepositItem",
    "DailyEstimatedDepositResponse",
    "DailyExecutionItem",
    "DailyExecutionResponse",
    "DailyExecutionStrengthItem",
    "DailyExecutionStrengthResponse",
    "DailyInstitutionalTradingItem",
    "DailyInstitutionalTradingResponse",
    "DailyRealizedProfitItem",
    "DailyRealizedProfitResponse",
    "DailyReturnDetailResponse",
    "DailySensitivityIndicatorItem",
    "DailySensitivityIndicatorResponse",
    "DailyStockPriceItem",
    "DailyStockPriceResponse",
    "DailyTradingByInvestorItem",
    "DailyTradingByInvestorResponse",
    "DailyTransactionDetailItem",
    "DailyTransactionDetailResponse",
    "DailyTrendItem",
    "DailyTrendResponse",
    "DepartedBrokersTodayItem",
    "DepartedBrokersTodayResponse",
    "DepositDetailItem",
    "DepositDetailResponse",
    "DetailedStockInfoResponse",
    "EstimatedAssetResponse",
    "EvaluationBalanceDetailItem",
    "EvaluationBalanceDetailResponse",
    "ExecutionInfoItem",
    "ExecutionInfoResponse",
    "FilledOrdersItem",
    "FilledOrdersResponse",
    "FilledPositionItem",
    "FilledPositionResponse",
    "ForeignTradingTrendItem",
    "ForeignTradingTrendResponse",
    "GoldSpotBalanceItem",
    "GoldSpotBalanceResponse",
    "GoldSpotBuyOrderResponse",
    "GoldSpotCancelOrderResponse",
    "GoldSpotDailyChartItem",
    "GoldSpotDailyChartResponse",
    "GoldSpotDailyTrendItem",
    "GoldSpotDailyTrendResponse",
    "GoldSpotDepositResponse",
    "GoldSpotExecutionTrendItem",
    "GoldSpotExecutionTrendResponse",
    "GoldSpotExpectedExecutionItem",
    "GoldSpotExpectedExecutionResponse",
    "GoldSpotIntradayMinuteChartItem",
    "GoldSpotIntradayMinuteChartResponse",
    "GoldSpotIntradayTickChartItem",
    "GoldSpotIntradayTickChartResponse",
    "GoldSpotInvestorStatusItem",
    "GoldSpotInvestorStatusResponse",
    "GoldSpotMinuteChartItem",
    "GoldSpotMinuteChartResponse",
    "GoldSpotModifyOrderResponse",
    "GoldSpotMonthlyChartItem",
    "GoldSpotMonthlyChartResponse",
    "GoldSpotOrderBookItem",
    "GoldSpotOrderBookResponse",
    "GoldSpotOrderExecutionAllItem",
    "GoldSpotOrderExecutionAllResponse",
    "GoldSpotOrderExecutionItem",
    "GoldSpotOrderExecutionResponse",
    "GoldSpotPriceInfoResponse",
    "GoldSpotSellOrderResponse",
    "GoldSpotTickChartItem",
    "GoldSpotTickChartResponse",
    "GoldSpotTransactionHistoryItem",
    "GoldSpotTransactionHistoryResponse",
    "GoldSpotUnfilledOrdersItem",
    "GoldSpotUnfilledOrdersResponse",
    "GoldSpotWeeklyChartItem",
    "GoldSpotWeeklyChartResponse",
    "HighLowPerItem",
    "HighLowPerResponse",
    "HourlyExecutionStrengthItem",
    "HourlyExecutionStrengthResponse",
    "IndustryCodeListItem",
    "IndustryCodeListResponse",
    "IndustryCurrentPriceItem",
    "IndustryCurrentPriceResponse",
    "IndustryDailyChartItem",
    "IndustryDailyChartResponse",
    "IndustryDailyPriceItem",
    "IndustryDailyPriceResponse",
    "IndustryInvestorNetBuyItem",
    "IndustryInvestorNetBuyResponse",
    "IndustryMinuteChartItem",
    "IndustryMinuteChartResponse",
    "IndustryMonthlyChartItem",
    "IndustryMonthlyChartResponse",
    "IndustryProgramTradingResponse",
    "IndustryStockPriceItem",
    "IndustryStockPriceResponse",
    "IndustryTickChartItem",
    "IndustryTickChartResponse",
    "IndustryWeeklyChartItem",
    "IndustryWeeklyChartResponse",
    "IndustryYearlyChartItem",
    "IndustryYearlyChartResponse",
    "InstitutionalStockResponse",
    "InstitutionalTradingTrendItem",
    "InstitutionalTradingTrendResponse",
    "IntradayInvestorChartItem",
    "IntradayInvestorChartResponse",
    "IntradayInvestorTradingItem",
    "IntradayInvestorTradingResponse",
    "InvestorInstitutionAggregateItem",
    "InvestorInstitutionAggregateResponse",
    "InvestorInstitutionByStockItem",
    "InvestorInstitutionByStockResponse",
    "InvestorInstitutionChartItem",
    "InvestorInstitutionChartResponse",
    "KiwoomResponse",
    "LendingDetailsItem",
    "LendingDetailsResponse",
    "LendingTrendByStockItem",
    "LendingTrendByStockResponse",
    "LendingTrendItem",
    "LendingTrendResponse",
    "LpDailyHoldingTrendItem",
    "LpDailyHoldingTrendResponse",
    "MainBrokersTodayItem",
    "MainBrokersTodayResponse",
    "MarginBuyOrderResponse",
    "MarginCancelOrderResponse",
    "MarginDetailResponse",
    "MarginLoanAvailableStocksItem",
    "MarginLoanAvailableStocksResponse",
    "MarginLoanInquiryResponse",
    "MarginModifyOrderResponse",
    "MarginSellOrderResponse",
    "MemberCompanyListItem",
    "MemberCompanyListResponse",
    "ModifyOrderResponse",
    "NearHighLowItem",
    "NearHighLowResponse",
    "NewHighLowItem",
    "NewHighLowResponse",
    "NextDaySettlementItem",
    "NextDaySettlementResponse",
    "OrderBookInfoResponse",
    "OrderExecutionDetailItem",
    "OrderExecutionDetailResponse",
    "OrderExecutionStatusItem",
    "OrderExecutionStatusResponse",
    "OrderVolumeRankingItem",
    "OrderVolumeRankingResponse",
    "OrderableQtyByCreditResponse",
    "OrderableQtyByMarginResponse",
    "OverallMarketPriceItem",
    "OverallMarketPriceResponse",
    "PremiumRateItem",
    "PremiumRateResponse",
    "PriceSpikeItem",
    "PriceSpikeResponse",
    "ProgramArbitrageBalanceItem",
    "ProgramArbitrageBalanceResponse",
    "ProgramBuyTop50Item",
    "ProgramBuyTop50Response",
    "ProgramTradingByDateItem",
    "ProgramTradingByDateResponse",
    "ProgramTradingByStockDayItem",
    "ProgramTradingByStockDayResponse",
    "ProgramTradingByStockItem",
    "ProgramTradingByStockResponse",
    "ProgramTradingByStockTimeItem",
    "ProgramTradingByStockTimeResponse",
    "ProgramTradingByTimeItem",
    "ProgramTradingByTimeResponse",
    "ProximityRateItem",
    "ProximityRateResponse",
    "RapidPriceChangeItem",
    "RapidPriceChangeResponse",
    "RealizedProfitByDateItem",
    "RealizedProfitByDateResponse",
    "RealizedProfitByPeriodItem",
    "RealizedProfitByPeriodResponse",
    "RealtimeStockInquiryRankItem",
    "RealtimeStockInquiryRankResponse",
    "ReturnRateItem",
    "ReturnRateResponse",
    "RightsIssuePriceItem",
    "RightsIssuePriceResponse",
    "SameDayNetBuyingRankItem",
    "SameDayNetBuyingRankResponse",
    "SellOrderResponse",
    "SensitivityIndicatorItem",
    "SensitivityIndicatorResponse",
    "ShortSellingTrendItem",
    "ShortSellingTrendResponse",
    "StockDailyChartItem",
    "StockDailyChartResponse",
    "StockDailyWeeklyMonthlyItem",
    "StockDailyWeeklyMonthlyResponse",
    "StockInfoInquiryResponse",
    "StockInfoListItem",
    "StockInfoListResponse",
    "StockInfoResponse",
    "StockMinuteChartItem",
    "StockMinuteChartResponse",
    "StockMinutePriceResponse",
    "StockMonthlyChartItem",
    "StockMonthlyChartResponse",
    "StockQuoteResponse",
    "StockTickChartItem",
    "StockTickChartResponse",
    "StockTradingAgentResponse",
    "StockWeeklyChartItem",
    "StockWeeklyChartResponse",
    "StockYearlyChartItem",
    "StockYearlyChartResponse",
    "SuddenOrderBookIncreaseItem",
    "SuddenOrderBookIncreaseResponse",
    "SuddenOrderRatioIncreaseItem",
    "SuddenOrderRatioIncreaseResponse",
    "SuddenVolumeIncreaseItem",
    "SuddenVolumeIncreaseResponse",
    "ThemeComponentStocksItem",
    "ThemeComponentStocksResponse",
    "ThemeGroupListItem",
    "ThemeGroupListResponse",
    "TimeNavItem",
    "TimeNavResponse",
    "TimeSegmentExecutionItem",
    "TimeSegmentExecutionResponse",
    "TimeSegmentTrendItem",
    "TimeSegmentTrendResponse",
    "TimeTrendItem",
    "TimeTrendResponse",
    "TodayAccountStatusResponse",
    "TodayRealizedProfitDetailItem",
    "TodayRealizedProfitDetailResponse",
    "TodayTradingJournalItem",
    "TodayTradingJournalResponse",
    "TodayVsYesterdayExecutionItem",
    "TodayVsYesterdayExecutionResponse",
    "TodayVsYesterdayVolumeItem",
    "TodayVsYesterdayVolumeResponse",
    "Top10LendingItem",
    "Top10LendingResponse",
    "TopBrokerByStockItem",
    "TopBrokerByStockResponse",
    "TopChangeRateItem",
    "TopChangeRateResponse",
    "TopCreditRatioItem",
    "TopCreditRatioResponse",
    "TopExpectedChangeRateItem",
    "TopExpectedChangeRateResponse",
    "TopForeignBrokerTradingItem",
    "TopForeignBrokerTradingResponse",
    "TopForeignConsecutiveBuyItem",
    "TopForeignConsecutiveBuyResponse",
    "TopForeignInstitutionTradesItem",
    "TopForeignInstitutionTradesResponse",
    "TopForeignLimitIncreaseItem",
    "TopForeignLimitIncreaseResponse",
    "TopForeignTradesByPeriodItem",
    "TopForeignTradesByPeriodResponse",
    "TopIntradayInvestorTradingItem",
    "TopIntradayInvestorTradingResponse",
    "TopNetBuyingBrokersItem",
    "TopNetBuyingBrokersResponse",
    "TopNetBuyingByBrokerItem",
    "TopNetBuyingByBrokerResponse",
    "TopOrderBookVolumeItem",
    "TopOrderBookVolumeResponse",
    "TopTradingValueItem",
    "TopTradingValueResponse",
    "TopVolumeTodayItem",
    "TopVolumeTodayResponse",
    "TopVolumeYesterdayItem",
    "TopVolumeYesterdayResponse",
    "TradingAgentInstantVolumeItem",
    "TradingAgentInstantVolumeResponse",
    "TradingAgentSupplyDemandItem",
    "TradingAgentSupplyDemandResponse",
    "TradingVolumeUpdateItem",
    "TradingVolumeUpdateResponse",
    "USBuyOrderResponse",
    "USCancelOrderResponse",
    "USChangeVsHighLowEtfItem",
    "USChangeVsHighLowEtfResponse",
    "USChangeVsHighLowItem",
    "USChangeVsHighLowResponse",
    "USConsecutiveRiseFallEtfItem",
    "USConsecutiveRiseFallEtfResponse",
    "USConsecutiveRiseFallItem",
    "USConsecutiveRiseFallResponse",
    "USConsecutiveRiseFallWatchlistItem",
    "USConsecutiveRiseFallWatchlistResponse",
    "USCurrentPriceResponse",
    "USDailyAccountReturnItem",
    "USDailyAccountReturnResponse",
    "USDailyChartItem",
    "USDailyChartResponse",
    "USDailyOrderExecutionsItem",
    "USDailyOrderExecutionsResponse",
    "USDailyPricesItem",
    "USDailyPricesResponse",
    "USDailyRealizedPnlByStockItem",
    "USDailyRealizedPnlByStockResponse",
    "USDailyRealizedPnlItem",
    "USDailyRealizedPnlResponse",
    "USDailyStockReturnItem",
    "USDailyStockReturnResponse",
    "USDailyTradesItem",
    "USDailyTradesResponse",
    "USDepositDetailResponse",
    "USDepositValuationByCurrencyItem",
    "USDepositValuationByCurrencyOnDateItem",
    "USDepositValuationByCurrencyOnDateResponse",
    "USDepositValuationByCurrencyResponse",
    "USEstimatedExchangeAmountResponse",
    "USEtfCategoryListItem",
    "USEtfCategoryListResponse",
    "USEtfEtnListItem",
    "USEtfEtnListResponse",
    "USExchangeListItem",
    "USExchangeListResponse",
    "USExchangeRateResponse",
    "USGapUpDownEtfItem",
    "USGapUpDownEtfResponse",
    "USGapUpDownItem",
    "USGapUpDownResponse",
    "USGroupDetailItem",
    "USGroupDetailResponse",
    "USGroupListItem",
    "USGroupListResponse",
    "USIndexListItem",
    "USIndexListResponse",
    "USKiwoomTopTradedEtfItem",
    "USKiwoomTopTradedEtfResponse",
    "USKiwoomTopTradedItem",
    "USKiwoomTopTradedResponse",
    "USKrwWithdrawableAmountResponse",
    "USLedgerBalanceItem",
    "USLedgerBalanceResponse",
    "USLedgerValuationItem",
    "USLedgerValuationResponse",
    "USMinuteChartItem",
    "USMinuteChartResponse",
    "USModifyOrderResponse",
    "USMonthlyAccountReturnItem",
    "USMonthlyAccountReturnResponse",
    "USMonthlyChartItem",
    "USMonthlyChartResponse",
    "USMonthlyRealizedPnlItem",
    "USMonthlyRealizedPnlResponse",
    "USMonthlyStockReturnItem",
    "USMonthlyStockReturnResponse",
    "USNearHighLowEtfItem",
    "USNearHighLowEtfResponse",
    "USNearHighLowItem",
    "USNearHighLowResponse",
    "USNearHighLowWatchlistItem",
    "USNearHighLowWatchlistResponse",
    "USNewHighLowEtfItem",
    "USNewHighLowEtfResponse",
    "USNewHighLowItem",
    "USNewHighLowResponse",
    "USOrderBookResponse",
    "USOrderableQuantityResponse",
    "USOrdersByPeriodItem",
    "USOrdersByPeriodResponse",
    "USOverseasDepositItem",
    "USOverseasDepositResponse",
    "USPeriodReturnResponse",
    "USPriceBandStocksEtfItem",
    "USPriceBandStocksEtfResponse",
    "USPriceBandStocksItem",
    "USPriceBandStocksResponse",
    "USPriceSurgeEtfItem",
    "USPriceSurgeEtfResponse",
    "USPriceSurgeItem",
    "USPriceSurgeResponse",
    "USPriceSurgeWatchlistItem",
    "USPriceSurgeWatchlistResponse",
    "USQuarterlyChartItem",
    "USQuarterlyChartResponse",
    "USRealizedPnlItem",
    "USRealizedPnlResponse",
    "USRealtimeLookupRankItem",
    "USRealtimeLookupRankResponse",
    "USRemainingRatioSurgeEtfItem",
    "USRemainingRatioSurgeEtfResponse",
    "USRemainingRatioSurgeItem",
    "USRemainingRatioSurgeResponse",
    "USRequestExchangeResponse",
    "USResearchItem",
    "USResearchResponse",
    "USRiseFallOnDateEtfItem",
    "USRiseFallOnDateEtfResponse",
    "USRiseFallOnDateItem",
    "USRiseFallOnDateResponse",
    "USSectorListItem",
    "USSectorListResponse",
    "USSectorPeriodReturnItem",
    "USSectorPeriodReturnResponse",
    "USSectorTopBottomChangeItem",
    "USSectorTopBottomChangeResponse",
    "USSellOrderResponse",
    "USStockListItem",
    "USStockListResponse",
    "USStockLookupResponse",
    "USTickChartItem",
    "USTickChartResponse",
    "USTodayOrderExecutionsItem",
    "USTodayOrderExecutionsResponse",
    "USTodayRealizedPnlByStockItem",
    "USTodayRealizedPnlByStockResponse",
    "USTodayRealizedPnlItem",
    "USTodayRealizedPnlResponse",
    "USTodayTradesItem",
    "USTodayTradesResponse",
    "USTodayTradesSummaryItem",
    "USTodayTradesSummaryResponse",
    "USTopChangeVsOpenEtfItem",
    "USTopChangeVsOpenEtfResponse",
    "USTopChangeVsOpenItem",
    "USTopChangeVsOpenResponse",
    "USTopChangeVsOpenWatchlistItem",
    "USTopChangeVsOpenWatchlistResponse",
    "USTopChangeVsPrevCloseEtfItem",
    "USTopChangeVsPrevCloseEtfResponse",
    "USTopChangeVsPrevCloseItem",
    "USTopChangeVsPrevCloseResponse",
    "USTopCumulativeChangeEtfItem",
    "USTopCumulativeChangeEtfResponse",
    "USTopCumulativeChangeItem",
    "USTopCumulativeChangeResponse",
    "USTopDaySessionDisparityEtfItem",
    "USTopDaySessionDisparityEtfResponse",
    "USTopDaySessionDisparityItem",
    "USTopDaySessionDisparityResponse",
    "USTopMarketCapEtfItem",
    "USTopMarketCapEtfResponse",
    "USTopMarketCapItem",
    "USTopMarketCapResponse",
    "USTopOrderBookRemainingEtfItem",
    "USTopOrderBookRemainingEtfResponse",
    "USTopOrderBookRemainingItem",
    "USTopOrderBookRemainingResponse",
    "USTopPeriodChangeEtfItem",
    "USTopPeriodChangeEtfResponse",
    "USTopPeriodChangeItem",
    "USTopPeriodChangeResponse",
    "USTopPeriodChangeWatchlistItem",
    "USTopPeriodChangeWatchlistResponse",
    "USTopPrevDayTradingEtfItem",
    "USTopPrevDayTradingEtfResponse",
    "USTopPrevDayTradingItem",
    "USTopPrevDayTradingResponse",
    "USTopTradeValueTodayEtfItem",
    "USTopTradeValueTodayEtfResponse",
    "USTopTradeValueTodayItem",
    "USTopTradeValueTodayResponse",
    "USTopTurnoverEtfItem",
    "USTopTurnoverEtfResponse",
    "USTopTurnoverItem",
    "USTopTurnoverResponse",
    "USTopVolumeTodayEtfItem",
    "USTopVolumeTodayEtfResponse",
    "USTopVolumeTodayItem",
    "USTopVolumeTodayResponse",
    "USTopWatchlistRegistrationsItem",
    "USTopWatchlistRegistrationsResponse",
    "USTradeDetailsItem",
    "USTradeDetailsResponse",
    "USTransactionHistoryItem",
    "USTransactionHistoryResponse",
    "USUnfilledOrdersItem",
    "USUnfilledOrdersResponse",
    "USValuationOnDateItem",
    "USValuationOnDateResponse",
    "USVolumeProfileConcentrationEtfItem",
    "USVolumeProfileConcentrationEtfResponse",
    "USVolumeProfileConcentrationItem",
    "USVolumeProfileConcentrationResponse",
    "USVolumeRenewalEtfItem",
    "USVolumeRenewalEtfResponse",
    "USVolumeRenewalItem",
    "USVolumeRenewalResponse",
    "USVolumeRenewalWatchlistItem",
    "USVolumeRenewalWatchlistResponse",
    "USVolumeSurgeEtfItem",
    "USVolumeSurgeEtfResponse",
    "USVolumeSurgeItem",
    "USVolumeSurgeResponse",
    "USWeeklyChartItem",
    "USWeeklyChartResponse",
    "USYearlyAccountReturnItem",
    "USYearlyAccountReturnResponse",
    "USYearlyChangeByEtfItem",
    "USYearlyChangeByEtfResponse",
    "USYearlyChangeBySectorItem",
    "USYearlyChangeBySectorResponse",
    "USYearlyChangeByStockItem",
    "USYearlyChangeByStockResponse",
    "USYearlyChartItem",
    "USYearlyChartResponse",
    "USYearlyStockChangeByEtfCategoryItem",
    "USYearlyStockChangeByEtfCategoryResponse",
    "USYearlyStockChangeBySectorItem",
    "USYearlyStockChangeBySectorResponse",
    "USYearlyStockReturnItem",
    "USYearlyStockReturnResponse",
    "UnfilledOrdersItem",
    "UnfilledOrdersResponse",
    "UnfilledSplitOrderDetailItem",
    "UnfilledSplitOrderDetailResponse",
    "UpperLowerLimitItem",
    "UpperLowerLimitResponse",
    "ViTriggeredStocksItem",
    "ViTriggeredStocksResponse",
    "VolumeConcentrationItem",
    "VolumeConcentrationResponse",
    "WatchlistStockInfoItem",
    "WatchlistStockInfoResponse",
    "WithdrawableAmountResponse",
]
