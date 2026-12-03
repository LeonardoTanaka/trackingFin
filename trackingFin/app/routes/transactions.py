from datetime import date as DateType

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.transactionDB import Transaction
from app.schemas.transaction import (
    CategorySummary,
    TransactionCreate,
    TransactionResponse,
    TransactionSummary,
    TransactionUpdate,
    TransactionType,
)

router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)


@router.get(
    "/",
    response_model=list[TransactionResponse],
    status_code=status.HTTP_200_OK
)
def get_transactions(
    transaction_type: TransactionType | None = None,
    category: str | None = None,
    start_date: DateType | None = None,
    end_date: DateType | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(Transaction)

    if transaction_type is not None:
        query = query.filter(
            Transaction.transaction_type == transaction_type
        )

    if category is not None:
        query = query.filter(
            Transaction.category == category
        )

    if start_date is not None:
        query = query.filter(
            Transaction.date >= start_date
        )

    if end_date is not None:
        query = query.filter(
            Transaction.date <= end_date
        )

    transactions = query.all()

    return transactions


@router.get(
    "/summary/category",
    response_model=list[CategorySummary],
    status_code=status.HTTP_200_OK
)
def get_category_summary(
    db: Session = Depends(get_db)
):
    transactions = db.query(Transaction).filter(
        Transaction.transaction_type == TransactionType.SAIDA
    ).all()

    category_totals = {}

    for transaction in transactions:
        if transaction.category not in category_totals:
            category_totals[transaction.category] = transaction.amount
        else:
            category_totals[transaction.category] += transaction.amount

    return [
        {
            "category": category,
            "total": total
        }
        for category, total in category_totals.items()
    ]


@router.get(
    "/summary",
    response_model=TransactionSummary,
    status_code=status.HTTP_200_OK
)
def get_transaction_summary(
    db: Session = Depends(get_db)
):
    transactions = db.query(Transaction).all()

    total_entradas = sum(
        transaction.amount
        for transaction in transactions
        if transaction.transaction_type == TransactionType.ENTRADA
    )

    total_saidas = sum(
        transaction.amount
        for transaction in transactions
        if transaction.transaction_type == TransactionType.SAIDA
    )

    saldo = total_entradas - total_saidas

    return {
        "total_entradas": total_entradas,
        "total_saidas": total_saidas,
        "saldo": saldo
    }


@router.get(
    "/{transaction_id}",
    response_model=TransactionResponse,
    status_code=status.HTTP_200_OK
)
def get_transaction(
    transaction_id: int,
    db: Session = Depends(get_db)
):
    transaction = db.query(Transaction).filter(
        Transaction.id == transaction_id
    ).first()

    if transaction is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transação não encontrada"
        )

    return transaction


@router.post(
    "/",
    response_model=TransactionResponse,
    status_code=status.HTTP_201_CREATED
)
def create_transaction(
    transaction: TransactionCreate,
    db: Session = Depends(get_db)
):
    new_transaction = Transaction(
        description=transaction.description,
        amount=transaction.amount,
        transaction_type=transaction.transaction_type,
        category=transaction.category,
        date=transaction.date
    )

    db.add(new_transaction)
    db.commit()
    db.refresh(new_transaction)

    return new_transaction


@router.put(
    "/{transaction_id}",
    response_model=TransactionResponse,
    status_code=status.HTTP_200_OK
)
def update_transaction(
    transaction_id: int,
    transaction_data: TransactionUpdate,
    db: Session = Depends(get_db)
):
    transaction = db.query(Transaction).filter(
        Transaction.id == transaction_id
    ).first()

    if transaction is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transação não encontrada"
        )

    update_data = transaction_data.model_dump(
        exclude_unset=True
    )

    for field, value in update_data.items():
        setattr(transaction, field, value)

    db.commit()
    db.refresh(transaction)

    return transaction


@router.delete(
    "/{transaction_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_transaction(
    transaction_id: int,
    db: Session = Depends(get_db)
):
    transaction = db.query(Transaction).filter(
        Transaction.id == transaction_id
    ).first()

    if transaction is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transação não encontrada"
        )

    db.delete(transaction)
    db.commit()

    return None