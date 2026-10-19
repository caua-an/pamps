from fastapi import FastAPI  
from .routes import main_router

app = FastAPI(
    title="PAMPS",
    version="1.0.0",
    description="Pamps is a posting micro blog, like X",
)

app.include_router(main_router)
