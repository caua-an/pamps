from fastapi import FastAPI  

app = FastAPI(
    title="PAMPS",
    version="1.0.0",
    description="Pamps is a posting micro blog, like X",
)

@app.get("/")
async def index():
    return {"hello": "world"}