from fastapi import FastAPI
from routes.routes import router

app = FastAPI()

app.include_router(router)

# changes for testing new branch -feature-task-filter