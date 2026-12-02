from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse

from app.config import Settings, get_settings
from app.sportmicro.client import SportmicroClient
from app.sportmicro.exceptions import SportmicroAPIError

app = FastAPI(title="Sports API Python Starter with Sportmicro", version="1.0.0")


@app.on_event("startup")
async def _startup() -> None:
    app.state.settings = get_settings()


@app.on_event("shutdown")
async def _shutdown() -> None:
    client = getattr(app.state, "sportmicro_client", None)
    if client is not None:
        await client.aclose()


def get_client(settings: Settings = Depends(get_settings)) -> SportmicroClient:
    client = getattr(app.state, "sportmicro_client", None)
    if client is None:
        client = SportmicroClient(settings)
        app.state.sportmicro_client = client
    return client


@app.exception_handler(SportmicroAPIError)
async def sportmicro_error_handler(_, exc: SportmicroAPIError):
    return JSONResponse(status_code=502, content={"detail": str(exc), "status_code": exc.status_code})


@app.get("/")
async def root() -> dict[str, str]:
    return {"message": "Sports API Python Starter with Sportmicro", "docs": "/docs"}


@app.get("/sports")
async def sports(client: SportmicroClient = Depends(get_client)):
    return await client.get_sports()


@app.get("/fixtures")
async def fixtures(league_id: str | None = Query(default=None), client: SportmicroClient = Depends(get_client)):
    return await client.get_fixtures(league_id=league_id)


@app.get("/live-scores")
async def live_scores(match_id: str | None = Query(default=None), client: SportmicroClient = Depends(get_client)):
    return await client.get_live_scores(match_id=match_id)


@app.get("/standings")
async def standings(league_id: str | None = Query(default=None), client: SportmicroClient = Depends(get_client)):
    return await client.get_standings(league_id=league_id)


@app.get("/players")
async def players(team_id: str | None = Query(default=None), client: SportmicroClient = Depends(get_client)):
    return await client.get_players(team_id=team_id)


@app.get("/player-statistics")
async def player_statistics(player_id: str | None = Query(default=None), client: SportmicroClient = Depends(get_client)):
    return await client.get_player_statistics(player_id=player_id)
