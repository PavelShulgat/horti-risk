from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.controllers.risk_controller import router as risk_router

app = FastAPI()
app.include_router(risk_router, prefix="/risk-analysis")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8500, reload=True)