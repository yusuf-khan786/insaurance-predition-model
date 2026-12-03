from fastapi import FastAPI

from app.core.logging_config import setup_logging
from app.routes.predictions import router as predictions_router


logger = setup_logging()

app = FastAPI()
app.include_router(predictions_router)
