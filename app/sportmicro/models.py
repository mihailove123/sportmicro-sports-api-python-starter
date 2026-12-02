from datetime import date, datetime
from typing import Any

try:
    from pydantic import BaseModel, ConfigDict, Field
except ImportError:  # pragma: no cover - fallback for validation runs without dependencies
    class ConfigDict(dict):
        pass

    class Field:  # type: ignore[no-redef]
        def __init__(self, default=None, default_factory=None):
            self.default = default
            self.default_factory = default_factory

    class BaseModel:
        def __init__(self, **data):
            for key, value in data.items():
                setattr(self, key, value)


class SportmicroItem(BaseModel):
    model_config = ConfigDict(extra="allow")

    id: str | int | None = None
    name: str | None = None
    label: str | None = None
    title: str | None = None
    status_type: str | None = None
    start_time: datetime | None = None
    date: date | None = None
    league_id: str | int | None = None
    season_id: str | int | None = None
    team_id: str | int | None = None
    player_id: str | int | None = None
    match_id: str | int | None = None
    statistics: dict[str, Any] | list[Any] | None = None


class SportmicroCollectionResponse(BaseModel):
    items: list[SportmicroItem] = Field(default_factory=list)
    count: int
