"""키·시크릿·토큰이 repr 과 DEBUG 로그에 남지 않는지 본다. 값은 전부 가짜다."""

from __future__ import annotations

import logging

import pytest

from kiwoom_client._env import EnvCredentials
from kiwoom_client._keychain import KeychainCredentials
from kiwoom_client.profiles import Profile, ProfileCredentials
from kiwoom_client.websocket import KiwoomWebSocket
from tests.test_websocket import FakeKiwoomServer

FAKE_KEY = "FAKE-app-key-0123456789"
FAKE_SECRET = "FAKE-secret-0123456789"
FAKE_TOKEN = "FAKE-token-0123456789"


@pytest.mark.parametrize(
    "credentials",
    [
        EnvCredentials(FAKE_KEY, FAKE_SECRET, True),
        KeychainCredentials(FAKE_KEY, FAKE_SECRET, True, "service", None),
        ProfileCredentials(FAKE_KEY, FAKE_SECRET, True, None, Profile("p", True, keychain="a")),
    ],
    ids=lambda c: type(c).__name__,
)
def test_credentials_repr_masks_key_and_secret(credentials):
    for text in (repr(credentials), str(credentials), f"{[credentials]}"):
        assert FAKE_KEY not in text and FAKE_SECRET not in text
        assert "****6789" in text and "is_mock=True" in text
    assert tuple(credentials)[:2] == (FAKE_KEY, FAKE_SECRET)  # 값 자체는 그대로


async def test_token_is_not_in_an_app_wide_debug_log(caplog):
    with caplog.at_level(logging.DEBUG):  # logging.basicConfig(level=DEBUG) 과 같다
        async with FakeKiwoomServer() as server:
            # 가짜 서버도 websockets 로 받은 프레임을 적는다 — 클라이언트 쪽만 본다.
            logging.getLogger("websockets.server").setLevel(logging.INFO)
            try:
                ws = KiwoomWebSocket(FAKE_TOKEN, ws_url=server.url)
                await ws.connect()
                await ws.disconnect()
            finally:
                logging.getLogger("websockets.server").setLevel(logging.NOTSET)
        assert server.tokens == [FAKE_TOKEN]
    assert "WebSocket login succeeded" in caplog.text
    assert FAKE_TOKEN not in caplog.text
