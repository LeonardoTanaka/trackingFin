from datetime import date as DateType
from decimal import Decimal
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class TransactionType(str, Enum):
    ENTRADA = "entrada"
    SAIDA = "saida"


class TransactionCreate(BaseModel):
    description: str = Field(
        min_length=1,
        max_length=255
    )

    amount: Decimal = Field(
        gt=0
    )

    transaction_type: TransactionType

    category: str = Field(
        min_length=1,
        max_length=100
    )

    date: DateType


class TransactionUpdate(BaseModel):
    description: str | None = Field(
        default=None,
        min_length=1,
        max_length=255
    )

    amount: Decimal | None = Field(
        default=None,
        gt=0
    )

    transaction_type: TransactionType | None = None

    category: str | None = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    date: DateType | None = None


class TransactionResponse(BaseModel):
    id: int
    description: str
    amount: Decimal
    transaction_type: TransactionType
    category: str
    date: DateType

    model_config = ConfigDict(from_attributes=True)


class TransactionSummary(BaseModel):
    total_entradas: Decimal
    total_saidas: Decimal
    saldo: Decimal


class CategorySummary(BaseModel):
    category: str
    total: Decimal