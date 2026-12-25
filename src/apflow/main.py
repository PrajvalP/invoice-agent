from fastapi import Depends, FastAPI, Response, status
from sqlalchemy import text
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session

from apflow.db import get_db

app = FastAPI()


# Platforms (Azure, Kubernetes) call this; 503 tells them "not ready, no traffic"
@app.get("/health")
def health(response: Response, db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
    except OperationalError:  # DB unreachable: report it instead of crashing
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return {"status": "degraded", "database": "unreachable"}
    return {"status": "ok", "database": "ok"}