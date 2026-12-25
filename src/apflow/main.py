from fastapi import Depends, FastAPI, Response, status, Request
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.exc import OperationalError, IntegrityError
from sqlalchemy.orm import Session

from apflow.db import get_db

from apflow.routers import suppliers

app = FastAPI()

app.include_router(suppliers.router)

# Platforms (Azure, Kubernetes) call this; 503 tells them "not ready, no traffic"
@app.get("/health")
def health(response: Response, db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
    except OperationalError:  # DB unreachable: report it instead of crashing
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return {"status": "degraded", "database": "unreachable"}
    return {"status": "ok", "database": "ok"}

# A database rule was broken (e.g. duplicate VAT number): answer 409, not a 500 crash
@app.exception_handler(IntegrityError)
def integrity_error_handler(request: Request, exc: IntegrityError):
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={"detail": "Conflicts with existing data (duplicate or invalid reference)"},
    )