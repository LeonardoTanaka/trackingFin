from fastapi import FastAPI

from app.database import Base, engine
from app.models.transactionDB import Transaction
from app.routes.transactions import router as transactions_router



Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="trackingFin API",
    description="API para gerenciamento financeiro pessoal",
    version="1.0.0"
)


@app.get("/")
def read_root():
    return {
        "message": "Bem-vindo à trackingFin API!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "online"
    }


app.include_router(transactions_router)