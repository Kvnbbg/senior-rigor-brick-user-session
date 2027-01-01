"""FastAPI entry point – thin orchestration layer.

Endpoints only validate input, call the service, and return sealed models.
No business logic lives here.
"""

from datetime import datetime

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse

from .models import SessionResponse, UserSession
from .service import SessionNotFoundError, get_user_session

app = FastAPI(
    title="Senior Rigor – User Session Brick",
    description="Isolated, strictly typed, sealed data models. No vibe coding.",
    version="1.0.0",
)


@app.get("/health", tags=["meta"])
async def health() -> dict[str, str]:
    return {"status": "ok", "brick": "user-session"}


@app.get(
    "/session/{user_id}",
    response_model=SessionResponse,
    response_model_exclude_unset=True,
    tags=["session"],
)
async def get_session(
    user_id: str = Query(..., min_length=1, max_length=64, pattern=r"^[a-zA-Z0-9_-]+$"),
) -> SessionResponse:
    try:
        session: UserSession = get_user_session(user_id)
        return SessionResponse(session=session)
    except SessionNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.exception_handler(Exception)
async def unhandled(request, exc: Exception):
    return JSONResponse(status_code=500, content={"detail": "Internal error"})
