from fastapi import FastAPI
from api.github_webhook import router

from api.github_webhook import (
    router
)

app = FastAPI(
    title="AI Code Review Bot"
)

app.include_router(
    router
)
