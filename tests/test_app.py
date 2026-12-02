from __future__ import annotations

import asyncio
import unittest
from urllib.error import HTTPError

from app.config import Settings
from app.sportmicro.client import SportmicroClient
from app.sportmicro.exceptions import SportmicroAPIError


class DummyResponse:
    def __init__(self, payload: dict | list) -> None:
        self._payload = payload

    def json(self):
        return self._payload

    def raise_for_status(self) -> None:
        return None


class DummyClient:
    def __init__(self, response: DummyResponse | Exception) -> None:
        self.response = response
        self.calls: list[tuple[str, dict | None]] = []
        self.closed = False

    async def get(self, path: str, params=None):
        self.calls.append((path, params))
        if isinstance(self.response, Exception):
            raise self.response
        return self.response

    async def aclose(self) -> None:
        self.closed = True


class FailingResponse:
    status_code = 500

    def raise_for_status(self) -> None:
        error = HTTPError(url="https://football.sportmicro.com/leagues", code=500, msg="boom", hdrs=None, fp=None)
        error.response = self
        raise error


class SportmicroClientTests(unittest.TestCase):
    def test_get_sports_parses_collection(self) -> None:
        async def run() -> None:
            client = SportmicroClient(
                Settings(SPORTMICRO_API_KEY="test-key", SPORTMICRO_BASE_URL="https://football.sportmicro.com"),
                http_client=DummyClient(DummyResponse([{"id": 1, "name": "Football"}])),
            )
            result = await client.get_sports()
            self.assertEqual(result.count, 1)
            self.assertEqual(result.items[0].name, "Football")

        asyncio.run(run())

    def test_http_error_becomes_sportmicro_api_error(self) -> None:
        async def run() -> None:
            client = SportmicroClient(
                Settings(SPORTMICRO_API_KEY="test-key", SPORTMICRO_BASE_URL="https://football.sportmicro.com"),
                http_client=DummyClient(FailingResponse()),
            )
            with self.assertRaises(SportmicroAPIError) as ctx:
                await client.get_sports()
            self.assertEqual(ctx.exception.status_code, 500)

        asyncio.run(run())

    def test_missing_api_key_raises_configuration_error(self) -> None:
        with self.assertRaises(Exception):
            SportmicroClient(Settings(SPORTMICRO_BASE_URL="https://football.sportmicro.com"), http_client=DummyClient(DummyResponse([])))


if __name__ == "__main__":
    unittest.main()
