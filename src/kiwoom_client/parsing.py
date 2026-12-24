"""Helpers for turning Kiwoom's raw string responses into usable Python values.

Kiwoom returns every field as a string, signed and comma-grouped: a price
arrives as ``"+70000"``, a change rate as ``"-1.23"``, a volume as
``"1,234,567"``. Left alone, every caller writes the same parsing code.

Two things must survive parsing untouched: identifiers whose leading zero
carries meaning (``"005930"``) and date-like fields that only look numeric
(``"20260815"``). :func:`to_number` alone sees only the value, so it keeps
any zero-padded string. :func:`normalize` also knows the field name: it keeps
identifiers, dates and code fields as strings and reads zero-padded amounts
(``"000000070000"``) as numbers.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping, Sequence
from typing import Any

__all__ = [
    "extract_records",
    "normalize",
    "ohlcv_rows",
    "to_dataframe",
    "to_number",
    "to_ohlcv",
]

# "--44900" is -44900: Kiwoom puts a second minus on some falling values (47
# times in the official response examples, e.g. ka10044 avg_pric_pre).
_NUMERIC = re.compile(r"^(?:--|[+-])?\d+(\.\d+)?$")

# Field-name suffixes whose values are identifiers or dates, not quantities.
# Matched against the whole name too, so a bare "dt" or "cd" is covered.
_TEXTUAL_SUFFIXES = (
    "_dt",
    "_date",
    "_ymd",
    "_cd",
    "_code",
    "_no",
    "_id",
    "_nm",
    "_name",
    "_tm",
    "_time",
)
_TEXTUAL_NAMES = frozenset(
    {"dt", "date", "ymd", "cd", "code", "no", "id", "nm", "name", "tm", "time"}
)

# Fields the suffixes above miss that still carry codes, serial numbers or
# clock times, not quantities. A short unpadded value under them is converted
# as before ("1" -> 1); a zero-padded one ("00", "0012345", "090102") and one of
# six digits or more (stock code "373220", time "152028") stay strings, so a
# column never mixes "005930" with 373220. tests/test_parsing.py checks the
# names against the TR catalog.
# - type/class codes: trde_tp="00", WebSocket type="00", stk_cls, elwrght_type,
#   profa_100tp
# - numbered codes: stk_cd_1, buy_trde_ori_cd_1
_CODE_PATTERN = re.compile(r"(?:^|_)\d*(?:tp|type|cls)$|_(?:cd|code|no)_?\d+$")
_LONG_CODE = re.compile(r"^\s*\d{6,}\s*$")
_CODE_NAMES = frozenset(
    {
        # REST and WebSocket fields named 코드·번호·구분·분류·일자 (catalog),
        # lower-cased
        "item",  # WebSocket REAL: the stock code the frame is about
        "acctno",
        "acnt_print",
        "auditinfo",
        "bgb",
        "cod2",
        "companyclassname",
        "dt_n",
        "gb",
        "gcod",
        "group",
        "jmcode",
        "mang_empno",
        "marketcode",
        "regday",
        "seq",
        "tm_n",
        "upsizename",
        # Real-time FIDs: 거래원코드, 구분, 주문·체결·계좌·화면·터미널 번호, 종목코드
        "146", "147", "148", "149", "150", "156", "157", "158", "159", "160",
        "215", "290", "337", "841", "843", "904", "905", "906", "907", "909",
        "912", "917", "920", "921", "922", "946", "1225", "2134", "9001", "9008",
        "9068", "9069", "9075", "9081", "9201", "9203",
        # US-stock (미국주식) fields: 구분 (REST gubun, WebSocket stexTp), real-time
        # FIDs 체결일자 22, 현지 체결시간 51020, 예약구분 50841, 통화코드 8043, 거래소코드 8046
        "gubun", "stextp", "22", "8043", "8046", "50841", "51020",
        # Real-time FIDs: 시간·시각·대출일·만기일 ("090102")
        "20", "21", "214", "567", "568", "908", "916", "918", "923", "1223",
        "1224", "1890", "1891", "1892",
    }
)


def is_textual_key(key: str) -> bool:
    """True if a field name marks its value as an identifier or date.

    Such values are kept as strings even when they parse as numbers — turning
    ``base_dt="20260815"`` into an int loses nothing but gains confusion, and
    an account number is not an amount.

    Args:
        key: A response field name, matched case-insensitively.

    Returns:
        True if the name is (or ends with ``_`` plus) one of ``dt``, ``date``,
        ``ymd``, ``cd``, ``code``, ``no``, ``id``, ``nm``, ``name``, ``tm``,
        ``time``.
    """
    lowered = key.lower()
    return lowered in _TEXTUAL_NAMES or lowered.endswith(_TEXTUAL_SUFFIXES)


def _is_code_key(key: str) -> bool:
    """True if a field name the textual suffixes miss still holds a code or time.

    :func:`normalize` keeps a value under such a key as a string when it is
    zero-padded or has six digits or more, and converts a shorter one.

    Args:
        key: A response field name, matched case-insensitively.

    Returns:
        True for type/class codes (``*_tp``, ``type``, ``*_cls``), numbered
        codes (``stk_cd_1``) and the names in ``_CODE_NAMES`` (WebSocket
        ``item``, real-time FIDs such as ``9203`` 주문번호 or ``908``
        주문/체결시간).
    """
    lowered = key.lower()
    return lowered in _CODE_NAMES or _CODE_PATTERN.search(lowered) is not None


def to_number(value: Any, *, padded: bool = False) -> Any:
    """Convert a Kiwoom numeric string to int/float, leaving anything else.

    Handles a leading ``+``/``-`` (and Kiwoom's ``--``, a negative number),
    comma grouping and surrounding whitespace.
    Blank strings become None. Strings with a meaningful leading zero
    (``"005930"``) and any non-numeric text are returned unchanged, unless
    ``padded`` is set.

    Args:
        value: A raw field value of any type.
        padded: Also read zero-padded digits as a number
            (``"000000070000"`` -> 70000, ``"-00000001200"`` -> -1200). Off by
            default: from the value alone a padded string may be a code.
            :func:`normalize` turns it on for fields that are not codes.

    Returns:
        int, float, None for blanks, or the original value untouched.
    """
    if not isinstance(value, str):
        return value

    stripped = value.strip()
    if not stripped:
        return None

    candidate = stripped.replace(",", "")
    if not _NUMERIC.match(candidate):
        return value

    digits = candidate.lstrip("+-")
    # "005930" is a code, not five thousand nine hundred thirty. "0" and
    # "0.5" are genuine numbers, so only a zero followed by another digit
    # marks a padded identifier.
    if not padded and len(digits) > 1 and digits[0] == "0" and digits[1] != ".":
        return value

    if candidate.startswith("--"):
        candidate = candidate[1:]
    if "." in candidate:
        return float(candidate)
    return int(candidate)


def normalize(
    data: Any,
    exclude: Iterable[str] | None = None,
) -> Any:
    """Recursively convert numeric strings in an API response.

    The field name decides how a value is read. Identifier and date fields
    (``stk_cd``, ``ord_no``, ``base_dt`` ...) stay strings. Code and time
    fields the name suffixes miss (``trde_tp``, WebSocket ``type``/``item``,
    real-time FIDs such as ``9203`` or ``908``) keep a zero-padded value and one
    of six digits or more as a string. Any other field is a quantity, so a
    zero-padded amount becomes a number (``"000000070000"`` -> 70000). A value
    with no field name (a bare string or list) is read like :func:`to_number`
    with its defaults.

    Args:
        data: A response dict, a list of records, or a single value.
        exclude: Field names to leave untouched, on top of the built-in
            identifier/date detection.

    Returns:
        A new structure of the same shape; the input is not mutated.
    """
    skip = frozenset(exclude or ())
    # Rows repeat the same few field names: decide once per name, not per cell.
    # True/False = to_number's ``padded``; None = leave the value alone.
    rules: dict[str, bool | None] = {}

    def _rule(key: str) -> bool | None:
        """How to read the values of field ``key``."""
        if key not in rules:
            keep = key in skip or is_textual_key(key)
            rules[key] = None if keep else not _is_code_key(key)
        return rules[key]

    def _walk(node: Any, key: str | None = None) -> Any:
        """Convert one node; list items inherit the field name of their list."""
        if isinstance(node, Mapping):
            return {k: _walk(v, k) for k, v in node.items()}
        if isinstance(node, (list, tuple)):
            return [_walk(item, key) for item in node]
        if key is None:
            return to_number(node)
        padded = _rule(key)
        if padded is None:
            return node
        if not padded and isinstance(node, str) and _LONG_CODE.match(node):
            return node
        return to_number(node, padded=padded)

    return _walk(data)


def extract_records(
    response: Any,
    key: str | None = None,
) -> tuple[str | None, list[dict[str, Any]]]:
    """Locate the list of records inside a Kiwoom response.

    Kiwoom names the payload key differently per endpoint (``stk_infr``,
    ``acnt_evlt_remn_indv_tot``, …), so callers otherwise hunt for it by hand.

    Args:
        response: A response dict; the list returned by ``request_all()``;
            or any iterable of rows (``api.paginate_rows(...)``) or of page
            dicts (``api.paginate(...)``, ``request_all()`` without
            ``data_key``), whose lists are joined.
        key: Payload key to use. Auto-detected when omitted — the longest
            list of dicts in the response wins (for pages: in the first page
            that has one).

    Returns:
        ``(key, records)``. The key is None when the response was already
        rows or held no record list.

    Raises:
        KeyError: If an explicit key is absent from a single response dict.
    """
    if isinstance(response, (str, bytes, bytearray)):
        return None, []

    if not isinstance(response, Mapping):
        if not isinstance(response, Iterable):
            return None, []
        items = [item for item in response if isinstance(item, dict)]
        if items and all(_is_page(item) for item in items):
            joined = _join_pages(items, key)
            if joined is not None:
                return joined
        return None, items

    if key is not None:
        if key not in response:
            raise KeyError(
                f"응답에 '{key}' 키가 없습니다. 사용 가능한 키: {sorted(response)}"
            )
        value = response[key]
        # str and bytes are Sequences too; their characters are not records.
        if isinstance(value, (str, bytes, bytearray)) or not isinstance(value, Sequence):
            return key, []
        return key, list(value)

    best_key: str | None = None
    best: list[dict[str, Any]] = []
    for candidate, value in response.items():
        if not isinstance(value, list) or not value:
            continue
        if not all(isinstance(item, dict) for item in value):
            continue  # a list of scalars is not a record set
        if len(value) > len(best):
            best_key, best = candidate, value

    return best_key, list(best)


def _is_page(item: Mapping[str, Any]) -> bool:
    """A whole response rather than a row: the client folds ``cont-yn`` into
    every page and Kiwoom puts ``return_code`` in each; rows carry neither."""
    return "cont-yn" in item or "return_code" in item


def _join_pages(
    pages: list[dict[str, Any]], key: str | None
) -> tuple[str | None, list[dict[str, Any]]] | None:
    """Join the record lists of several pages, as ``request_all(data_key=...)`` does.

    Args:
        pages: Page dicts, in order.
        key: List key; when None, the key auto-detected in the first page that
            holds records.

    Returns:
        ``(key, records)``; a page without the key (an empty last page) adds
        nothing. None when no key was given and no page holds a record list —
        the pages are then the records, as before.
    """
    if key is None:
        for page in pages:
            key, _ = extract_records(page)
            if key is not None:
                break
        else:
            return None
    records: list[dict[str, Any]] = []
    for page in pages:
        value = page.get(key)
        if isinstance(value, list):
            records.extend(item for item in value if isinstance(item, dict))
    return key, records


def to_dataframe(
    response: Any,
    key: str | None = None,
    numeric: bool = True,
) -> Any:
    """Turn a Kiwoom response into a pandas DataFrame.

    Args:
        response: A response dict, the list returned by ``request_all()``,
            or rows/pages from ``api.paginate_rows()``/``api.paginate()``
            (see :func:`extract_records`).
        key: Payload key to use. Auto-detected when omitted.
        numeric: Convert numeric strings to int/float, zero-padded amounts
            included, as :func:`normalize` does. Identifier, date and code
            fields stay strings regardless.

    Returns:
        A pandas DataFrame — empty if the response held no records.

    Raises:
        ImportError: If pandas is not installed.
        KeyError: If an explicit key is absent from the response.
    """
    pd = _import_pandas()
    _, records = extract_records(response, key)
    if numeric:
        records = normalize(records)
    return pd.DataFrame(records)


# Field names across Kiwoom's chart TRs (stock ka10079-ka10094, sector
# ka20004-ka20019, gold spot ka50079-ka50092), per the official spec.
_TIME_FIELDS = ("cntr_tm", "dt")
_OHLCV_FIELDS: dict[str, tuple[str, ...]] = {
    "open": ("open_pric",),
    "high": ("high_pric",),
    "low": ("low_pric",),
    "close": ("cur_prc", "cntr_pric"),
    "volume": ("trde_qty", "acc_trde_qty"),
}
_TIME_FORMATS = {8: "%Y%m%d", 12: "%Y%m%d%H%M", 14: "%Y%m%d%H%M%S"}


def _unsigned_number(value: Any) -> Any:
    """Parse a chart price/volume, dropping the direction sign.

    Minute/tick charts send ``"-70000"`` for a price that is *down*, not
    negative; an OHLC price or a volume is never below zero. Zero-padded
    values (``"000070000"``) are numbers here, unlike in :func:`to_number`.

    Args:
        value: A raw field value; non-strings are returned unchanged.

    Returns:
        An ``int`` or ``float`` without sign or commas, the value itself if it
        is not a string, or None for blank or unparseable text.
    """
    if not isinstance(value, str):
        return value
    text = value.strip().replace(",", "").lstrip("+-")
    if not text:
        return None
    try:
        return int(text)
    except ValueError:
        try:
            return float(text)
        except ValueError:
            return None


def _pick(record: Mapping[str, Any], names: tuple[str, ...]) -> str | None:
    """The first of ``names`` present in ``record``.

    Args:
        record: One response record.
        names: Candidate field names, in order of preference.

    Returns:
        The first name that is a key of ``record``, or None.
    """
    for name in names:
        if name in record:
            return name
    return None


def to_ohlcv(
    response: Any,
    key: str | None = None,
    keep: Iterable[str] = (),
) -> Any:
    """Turn a chart response into an OHLCV DataFrame indexed by time.

    Works for the stock, sector and gold-spot chart TRs (tick, minute, daily,
    weekly, monthly, yearly), single page, the list from ``request_all()``, or the rows/pages from
    ``api.paginate_rows()``/``api.paginate()``.

    The result has columns ``open``, ``high``, ``low``, ``close``, ``volume``
    and a ``DatetimeIndex`` named ``date`` (daily and longer) or ``datetime``
    (intraday), sorted oldest first — Kiwoom sends newest first.

    Notes:
        - Prices lose their direction sign (``"-70000"`` -> ``70000``).
        - Sector (업종) index values come as Kiwoom sends them, i.e. with the
          decimal point removed (``"265012"`` for 2650.12).
        - :func:`to_dataframe` is unchanged and still returns every raw field.

    Args:
        response: A chart response dict, the list from ``request_all()``, or
            the rows/pages from ``api.paginate_rows()``/``api.paginate()``.
        key: Payload key (e.g. ``"stk_dt_pole_chart_qry"``). Auto-detected
            when omitted.
        keep: Extra fields to carry over as columns, numeric-converted with
            :func:`to_number` (e.g. ``["trde_prica"]`` for 거래대금 — its unit
            differs per TR: 백만원 for daily, 원 for weekly/monthly).

    Returns:
        A pandas DataFrame; empty (with the OHLCV columns) for no records.

    Raises:
        ImportError: If pandas is not installed.
        KeyError: If the records have no time or price fields, i.e. the
            response is not a chart.
    """
    pd = _import_pandas()
    _, records = extract_records(response, key)
    columns = list(_OHLCV_FIELDS)
    extra = list(keep)
    if not records:
        empty = pd.DataFrame(columns=columns + extra)
        empty.index = pd.DatetimeIndex([], name="datetime")
        return empty

    source, stamps, fmt = _ohlcv_layout(records)
    data = {
        column: [_unsigned_number(record.get(name)) for record in records]
        for column, name in source.items()
    }
    for name in extra:
        data[name] = [to_number(record.get(name)) for record in records]

    index = pd.DatetimeIndex(
        pd.to_datetime(stamps, format=fmt), name="date" if fmt == "%Y%m%d" else "datetime"
    )
    frame = pd.DataFrame(data, index=index, columns=columns + extra)
    return frame.iloc[_oldest_first(stamps)]


def _ohlcv_layout(
    records: list[dict[str, Any]],
) -> tuple[dict[str, str], list[str], str]:
    """A chart's OHLCV source fields, raw time stamps and their strptime format.

    Field names are detected from the first record.

    Args:
        records: Chart records; must not be empty.

    Returns:
        ``(source, stamps, fmt)``: OHLCV column → response field name, the
        stripped time stamp of each record, and ``"%Y%m%d"``,
        ``"%Y%m%d%H%M"`` or ``"%Y%m%d%H%M%S"``.

    Raises:
        KeyError: no time or price fields — not a chart.
        ValueError: time stamps of an unknown or mixed width.
    """
    first = records[0]
    time_field = _pick(first, _TIME_FIELDS)
    if time_field is None:
        raise KeyError(
            f"차트 응답이 아닙니다: 시간 필드({', '.join(_TIME_FIELDS)})가 없습니다. "
            f"필드: {sorted(first)}"
        )
    source = {}
    for column, names in _OHLCV_FIELDS.items():
        name = _pick(first, names)
        if name is None:
            raise KeyError(
                f"차트 응답이 아닙니다: {column} 필드({', '.join(names)})가 없습니다. "
                f"필드: {sorted(first)}"
            )
        source[column] = name

    stamps = [str(record.get(time_field, "")).strip() for record in records]
    widths = {len(stamp) for stamp in stamps}
    fmt = _TIME_FORMATS.get(widths.pop()) if len(widths) == 1 else None
    if fmt is None:
        raise ValueError(f"{time_field} 형식을 알 수 없습니다: {stamps[:3]}")
    return source, stamps, fmt


def _oldest_first(stamps: list[str]) -> list[int]:
    """Row order that sorts ``stamps`` ascending, ties included.

    Tick charts carry many rows per second. Kiwoom sends newest first, so
    rows sharing a stamp are reversed too; rows that already come oldest
    first, or all share one stamp (direction unknown), keep their order.

    Args:
        stamps: Raw time stamps of one width, in response order; not empty.

    Returns:
        Indexes into ``stamps``.
    """
    order = list(range(len(stamps)))
    if stamps[0] > stamps[-1]:
        order.reverse()
    return sorted(order, key=lambda i: stamps[i])


def _iso_stamp(stamp: str) -> str:
    """``"20261124"`` → ``"2026-11-24"``; 12/14 digits → ``"2026-11-24T09:01:00"``.

    Args:
        stamp: An 8-, 12- or 14-digit Kiwoom time stamp.

    Returns:
        An ISO 8601 date, or a date-time with ``:00`` seconds for 12 digits.
    """
    if len(stamp) == 8:
        return f"{stamp[:4]}-{stamp[4:6]}-{stamp[6:]}"
    seconds = stamp[12:14] or "00"
    return f"{stamp[:4]}-{stamp[4:6]}-{stamp[6:8]}T{stamp[8:10]}:{stamp[10:12]}:{seconds}"


def ohlcv_rows(
    response: Any,
    key: str | None = None,
    keep: Iterable[str] = (),
) -> list[dict[str, Any]]:
    """Like :func:`to_ohlcv`, but a list of plain dicts — no pandas needed.

    Each row is ``{"date": "2026-11-24", "open": ..., "high": ..., "low": ...,
    "close": ..., "volume": ...}`` (``"datetime": "2026-11-24T09:01:00"`` for
    intraday charts), oldest first. Field detection, sign handling and errors
    are those of :func:`to_ohlcv`; ``keep`` adds extra fields the same way.

    Args:
        response: A chart response dict, the list from ``request_all()``, or
            the rows/pages from ``api.paginate_rows()``/``api.paginate()``.
        key: Payload key. Auto-detected when omitted.
        keep: Extra fields to carry over, numeric-converted with :func:`to_number`.

    Returns:
        Rows sorted by time, oldest first; empty for no records.

    Raises:
        KeyError: If the records have no time or price fields.
        ValueError: If the time stamps have an unknown or mixed width.
    """
    _, records = extract_records(response, key)
    if not records:
        return []
    source, stamps, fmt = _ohlcv_layout(records)
    time_key = "date" if fmt == "%Y%m%d" else "datetime"
    extra = list(keep)
    rows = []
    for stamp, record in zip(stamps, records, strict=True):
        row: dict[str, Any] = {time_key: _iso_stamp(stamp)}
        for column, name in source.items():
            row[column] = _unsigned_number(record.get(name))
        for name in extra:
            row[name] = to_number(record.get(name))
        rows.append(row)
    return [rows[i] for i in _oldest_first(stamps)]


def _import_pandas() -> Any:
    """Import pandas lazily, so it stays an optional dependency.

    Returns:
        The ``pandas`` module.

    Raises:
        ImportError: If pandas is not installed (or blocked with a ``None``
            entry in ``sys.modules``), with the install command in the message.
    """
    try:
        import pandas
    except ImportError as exc:  # pragma: no cover - exercised via sys.modules
        raise ImportError(
            "to_dataframe() 에는 pandas 가 필요합니다. "
            "설치: pip install 'kiwoom-client[pandas]'"
        ) from exc
    if pandas is None:  # sys.modules sentinel used by the tests
        raise ImportError(
            "to_dataframe() 에는 pandas 가 필요합니다. "
            "설치: pip install 'kiwoom-client[pandas]'"
        )
    return pandas
