"""Health / liveness router — dependency-free probes."""

from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.get("/")
def root() -> dict[str, str]:
    """Root liveness probe — the deploy node health-checks this path."""
    return {"status": "ok"}


@router.get("/health")
def health() -> dict[str, str]:
    """Conventional liveness / monitoring endpoint."""
    return {"status": "ok"}
