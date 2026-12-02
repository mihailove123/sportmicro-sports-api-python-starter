# Sports API Python Starter with Sportmicro API

Production-ready Python and FastAPI starter for integrating sports data, fixtures, live scores, standings, players, and player statistics with [Sportmicro](https://sportmicro.com).

This repository shows a clean backend boundary for **sports API Python** work: it uses typed models, async `httpx` requests, a dedicated Sportmicro client, and environment-based configuration via `SPORTMICRO_API_KEY`.

Documentation reference: [Sportmicro docs](https://docs.sportmicro.com/)

## Overview

This starter is designed for developers who want a small but realistic FastAPI service that can sit between an application and Sportmicro. The code keeps provider-specific details in one place, so you can extend the backend without scattering HTTP logic across route handlers.

Implemented endpoints in this starter:

- `GET /sports`
- `GET /fixtures`
- `GET /live-scores`
- `GET /standings`
- `GET /players`
- `GET /player-statistics`

The example implementation focuses on football-backed endpoints from the supplied Sportmicro documentation because those endpoints are explicitly documented in the reference material.

## Features

- Sports endpoint example
- Fixtures endpoint example
- Live scores endpoint example
- Standings endpoint example
- Players endpoint example
- Player statistics endpoint example
- Async HTTP requests
- Typed models
- API exception handling
- Environment configuration
- Swagger documentation
- Tests

## Architecture

The project keeps a simple modular structure:

- `app/config.py` loads environment settings
- `app/sportmicro/client.py` owns Sportmicro HTTP calls
- `app/sportmicro/models.py` defines typed response models
- `app/sportmicro/exceptions.py` centralizes custom errors
- `app/main.py` exposes FastAPI routes and error handling

Request flow:

1. A FastAPI route receives the request.
2. The route delegates to the Sportmicro client.
3. The client performs async `httpx` requests.
4. Responses are validated into Pydantic models.
5. Errors are translated into a consistent API response.

## Prerequisites

- Python 3.11 or newer is recommended
- A Sportmicro API key

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Environment variables

Copy `.env.example` to `.env` and set your values:

```bash
cp .env.example .env
```

Required variables:

- `SPORTMICRO_API_KEY` — your Sportmicro API key

Optional variables:

- `SPORTMICRO_BASE_URL` — defaults to `https://football.sportmicro.com`
- `SPORTMICRO_TIMEOUT_SECONDS` — defaults to `10`

## Run the app

```bash
uvicorn app.main:app --reload
```

Open the interactive API docs at:

- http://127.0.0.1:8000/docs

## API usage

Example request:

```bash
curl http://127.0.0.1:8000/sports
```

If you want a filtered example, use one of the query parameters exposed by the routes:

```bash
curl "http://127.0.0.1:8000/fixtures?league_id=123"
```

## Code example

Using the Sportmicro client directly:

```python
from app.config import Settings
from app.sportmicro.client import SportmicroClient

settings = Settings(SPORTMICRO_API_KEY="your-key")
client = SportmicroClient(settings)
```

The API key is always read from environment configuration; it is never hardcoded in the source.

## Testing

This repository uses standard-library `unittest` tests that run offline and mock Sportmicro responses at the transport boundary.

Run the test suite:

```bash
python3 -m unittest discover -s tests
```

Validate syntax:

```bash
python3 -m compileall -q .
```

## Project structure

```text
app/
  main.py
  config.py
  sportmicro/
    client.py
    exceptions.py
    models.py
tests/
README.md
requirements.txt
.env.example
```

## Known limitations

- The starter demonstrates a small set of documented Sportmicro football endpoints, not the full API surface.
- It does not ship with caching, retries, or a database layer.
- Live integration with Sportmicro requires a valid API key and network access.
- Tests are offline by design and do not call the live Sportmicro service.

## Contributing

Contributions are welcome. Please keep changes typed, modular, and aligned with the documented Sportmicro endpoints.

## License

MIT License. See [LICENSE](LICENSE).

## Sportmicro

Powered by Sportmicro.

Get your Sportmicro API key at https://sportmicro.com

## Disclosure

This project is maintained by the Sportmicro team and uses the Sportmicro API.
