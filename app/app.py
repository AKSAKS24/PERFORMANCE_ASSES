from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="ABAP Performance Analyzer", version="1.0.0")

# Keep main clean: just include router
app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)