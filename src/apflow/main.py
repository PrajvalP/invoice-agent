from fastapi import FastAPI

# "apflow.main:app" in the run command points to this variable
app = FastAPI()


# Platforms (Azure, Kubernetes) call this to check the app is alive
@app.get("/health")
def health():
    return {"status": "ok"}