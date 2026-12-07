from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from jobfeed.feed import load, search

app = FastAPI(title="Job Feed API")

BASE_DIR = Path(__file__).resolve().parent
JOBS_FILE = BASE_DIR / "data" / "jobs.json"
FRONTEND_DIR = BASE_DIR / "frontend"


@app.get("/jobs")
def get_jobs(
    city: str | None = None,
    q: str | None = None,
    fresher_only: bool = True
):
    jobs = load(str(JOBS_FILE))

    results = search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )

    return {
        "count": len(results),
        "jobs": results
    }


# Keep this after the API routes.
app.mount(
    "/",
    StaticFiles(directory=FRONTEND_DIR, html=True),
    name="frontend"
)