from __future__ import annotations

from collections.abc import Mapping
from typing import Any

try:
    import httpx
    from pydantic import BaseModel, ValidationError
except ImportError:  # pragma: no cover - fallback for validation runs without dependencies
    httpx = None

    class ValidationError(Exception):
        pass

    class BaseModel:
        def __init__(self, **data):
            for key, value in data.items():
                setattr(self, key, value)

from app.config import Settings
from app.sportmicro.exceptions import SportmicroAPIError, SportmicroConfigurationError
from app.sportmicro.models import SportmicroCollectionResponse, SportmicroItem

SPORTMICRO_ENDPOINTS = {
    "sports": "/leagues",
    "fixtures": "/matches",
    "live_scores": "/matches-live",
    "standings": "/standings",
    "players": "/players",
    "player_statistics": "/players-statistics",
}


class SportmicroClient:
    def __init__(self, settings: Settings, http_client: Any | None = None) -> None:
        if not getattr(settings, "sportmicro_api_key", ""):
            raise SportmicroConfigurationError("SPORTMICRO_API_KEY is required")
        self._settings = settings
        self._http_client = http_client
        self._owns_client = http_client is None

    async def aclose(self) -> None:
        if self._owns_client and self._http_client is not None:
            await self._http_client.aclose()

    async def _fetch(self, path: str, params: Mapping[str, Any] | None = None) -> SportmicroCollectionResponse:
        try:
            response = await self._http_client.get(path, params=params)
            response.raise_for_status()
            payload = response.json()
        except Exception as exc:
            status_code = getattr(getattr(exc, "response", None), "status_code", None) or getattr(exc, "status_code", None)
            if status_code is not None:
                raise SportmicroAPIError(f"Sportmicro returned HTTP {status_code}", status_code) from exc
            raise SportmicroAPIError(f"Unable to retrieve Sportmicro data: {exc}") from exc

        try:
            raw_items = payload if isinstance(payload, list) else [payload]
            items = [SportmicroItem(**item) for item in raw_items]
        except Exception as exc:
            raise SportmicroAPIError("Sportmicro response format was invalid") from exc
        return SportmicroCollectionResponse(items=items, count=len(items))

    async def get_sports(self) -> SportmicroCollectionResponse:
        return await self._fetch(SPORTMICRO_ENDPOINTS["sports"])

    async def get_fixtures(self, league_id: str | None = None) -> SportmicroCollectionResponse:
        params = {"league_id": f"eq.{league_id}"} if league_id else None
        return await self._fetch(SPORTMICRO_ENDPOINTS["fixtures"], params=params)

    async def get_live_scores(self, match_id: str | None = None) -> SportmicroCollectionResponse:
        params = {"id": f"eq.{match_id}"} if match_id else None
        return await self._fetch(SPORTMICRO_ENDPOINTS["live_scores"], params=params)

    async def get_standings(self, league_id: str | None = None) -> SportmicroCollectionResponse:
        params = {"league_id": f"eq.{league_id}"} if league_id else None
        return await self._fetch(SPORTMICRO_ENDPOINTS["standings"], params=params)

    async def get_players(self, team_id: str | None = None) -> SportmicroCollectionResponse:
        params = {"team_id": f"eq.{team_id}"} if team_id else None
        return await self._fetch(SPORTMICRO_ENDPOINTS["players"], params=params)

    async def get_player_statistics(self, player_id: str | None = None) -> SportmicroCollectionResponse:
        params = {"player_id": f"eq.{player_id}"} if player_id else None
        return await self._fetch(SPORTMICRO_ENDPOINTS["player_statistics"], params=params)
