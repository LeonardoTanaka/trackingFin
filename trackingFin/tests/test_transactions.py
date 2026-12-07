
def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "online"
    }


def test_create_transaction(client):
    transaction_data = {
        "description": "Salário",
        "amount": 3000,
        "transaction_type": "entrada",
        "category": "Trabalho",
        "date": "2026-08-31"
    }

    response = client.post(
        "/transactions/",
        json=transaction_data
    )

    assert response.status_code == 201

    data = response.json()

    assert data["id"] is not None
    assert data["description"] == "Salário"
    assert data["amount"] == "3000.00"
    assert data["transaction_type"] == "entrada"
    assert data["category"] == "Trabalho"
    assert data["date"] == "2026-08-31"


def test_get_transactions(client):
    transaction_data = {
        "description": "Mercado",
        "amount": 150.50,
        "transaction_type": "saida",
        "category": "Alimentação",
        "date": "2026-08-31"
    }

    create_response = client.post(
        "/transactions/",
        json=transaction_data
    )

    assert create_response.status_code == 201

    response = client.get("/transactions/")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["description"] == "Mercado"
    assert data[0]["amount"] == "150.50"
    assert data[0]["transaction_type"] == "saida"
    assert data[0]["category"] == "Alimentação"
    assert data[0]["date"] == "2026-08-31"


def test_get_transaction_by_id(client):
    transaction_data = {
        "description": "Aluguel",
        "amount": 1200,
        "transaction_type": "saida",
        "category": "Moradia",
        "date": "2026-08-31"
    }

    create_response = client.post(
        "/transactions/",
        json=transaction_data
    )

    assert create_response.status_code == 201

    created_transaction = create_response.json()
    transaction_id = created_transaction["id"]

    response = client.get(
        f"/transactions/{transaction_id}"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == transaction_id
    assert data["description"] == "Aluguel"
    assert data["amount"] == "1200.00"
    assert data["transaction_type"] == "saida"
    assert data["category"] == "Moradia"
    assert data["date"] == "2026-08-31"


def test_get_transaction_not_found(client):
    response = client.get("/transactions/999999")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Transação não encontrada"
    }


def test_update_transaction(client):
    transaction_data = {
        "description": "Aluguel",
        "amount": 1200,
        "transaction_type": "saida",
        "category": "Moradia",
        "date": "2026-08-31"
    }

    create_response = client.post(
        "/transactions/",
        json=transaction_data
    )

    assert create_response.status_code == 201

    created_transaction = create_response.json()
    transaction_id = created_transaction["id"]

    update_response = client.put(
        f"/transactions/{transaction_id}",
        json={
            "amount": 1500
        }
    )

    assert update_response.status_code == 200

    data = update_response.json()

    assert data["id"] == transaction_id
    assert data["description"] == "Aluguel"
    assert data["amount"] == "1500.00"
    assert data["transaction_type"] == "saida"
    assert data["category"] == "Moradia"
    assert data["date"] == "2026-08-31"


def test_delete_transaction(client):
    transaction_data = {
        "description": "Conta de luz",
        "amount": 200,
        "transaction_type": "saida",
        "category": "Contas",
        "date": "2026-08-31"
    }

    create_response = client.post(
        "/transactions/",
        json=transaction_data
    )

    assert create_response.status_code == 201

    created_transaction = create_response.json()
    transaction_id = created_transaction["id"]

    delete_response = client.delete(
        f"/transactions/{transaction_id}"
    )

    assert delete_response.status_code == 204

    get_response = client.get(
        f"/transactions/{transaction_id}"
    )

    assert get_response.status_code == 404
    assert get_response.json() == {
        "detail": "Transação não encontrada"
    }


def test_create_transaction_invalid_type(client):
    transaction_data = {
        "description": "Teste inválido",
        "amount": 100,
        "transaction_type": "banana",
        "category": "Teste",
        "date": "2026-08-31"
    }

    response = client.post(
        "/transactions/",
        json=transaction_data
    )

    assert response.status_code == 422


def test_create_transaction_invalid_amount(client):
    transaction_data = {
        "description": "Teste valor inválido",
        "amount": -100,
        "transaction_type": "saida",
        "category": "Teste",
        "date": "2026-08-31"
    }

    response = client.post(
        "/transactions/",
        json=transaction_data
    )

    assert response.status_code == 422


def test_create_transaction_zero_amount(client):
    transaction_data = {
        "description": "Teste valor zero",
        "amount": 0,
        "transaction_type": "saida",
        "category": "Teste",
        "date": "2026-08-31"
    }

    response = client.post(
        "/transactions/",
        json=transaction_data
    )

    assert response.status_code == 422


def test_update_transaction_not_found(client):
    update_data = {
        "amount": 500
    }

    response = client.put(
        "/transactions/999999",
        json=update_data
    )

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Transação não encontrada"
    }


def test_delete_transaction_not_found(client):
    response = client.delete("/transactions/999999")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Transação não encontrada"
    }


def test_create_transaction_missing_required_field(client):
    transaction_data = {
        "amount": 100,
        "transaction_type": "entrada",
        "category": "Teste",
        "date": "2026-08-31"
    }

    response = client.post(
        "/transactions/",
        json=transaction_data
    )

    assert response.status_code == 422



def test_create_transaction_description_too_long(client):
    transaction_data = {
        "description": "a" * 256,
        "amount": 100,
        "transaction_type": "entrada",
        "category": "Teste",
        "date": "2026-08-31"
    }

    response = client.post(
        "/transactions/",
        json=transaction_data
    )

    assert response.status_code == 422


def test_create_transaction_category_too_long(client):
    transaction_data = {
        "description": "Teste",
        "amount": 100,
        "transaction_type": "entrada",
        "category": "a" * 101,
        "date": "2026-08-31"
    }

    response = client.post(
        "/transactions/",
        json=transaction_data
    )

    assert response.status_code == 422


def test_filter_transactions_by_type(client):
    transactions = [
        {
            "description": "Salário",
            "amount": 3000,
            "transaction_type": "entrada",
            "category": "Trabalho",
            "date": "2026-08-31"
        },
        {
            "description": "Aluguel",
            "amount": 1200,
            "transaction_type": "saida",
            "category": "Moradia",
            "date": "2026-08-31"
        },
        {
            "description": "Freelance",
            "amount": 500,
            "transaction_type": "entrada",
            "category": "Trabalho",
            "date": "2026-08-31"
        }
    ]

    for transaction in transactions:
        response = client.post(
            "/transactions/",
            json=transaction
        )

        assert response.status_code == 201

    response = client.get(
        "/transactions/?transaction_type=entrada"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2

    for transaction in data:
        assert transaction["transaction_type"] == "entrada"


def test_filter_transactions_by_type_saida(client):
    transactions = [
        {
            "description": "Mercado",
            "amount": 300,
            "transaction_type": "saida",
            "category": "Alimentação",
            "date": "2026-08-31"
        },
        {
            "description": "Salário",
            "amount": 3000,
            "transaction_type": "entrada",
            "category": "Trabalho",
            "date": "2026-08-31"
        }
    ]

    for transaction in transactions:
        response = client.post(
            "/transactions/",
            json=transaction
        )

        assert response.status_code == 201

    response = client.get(
        "/transactions/?transaction_type=saida"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["transaction_type"] == "saida"
    assert data[0]["description"] == "Mercado"


def test_filter_transactions_without_filter(client):
    transactions = [
        {
            "description": "Salário",
            "amount": 3000,
            "transaction_type": "entrada",
            "category": "Trabalho",
            "date": "2026-08-31"
        },
        {
            "description": "Aluguel",
            "amount": 1200,
            "transaction_type": "saida",
            "category": "Moradia",
            "date": "2026-08-31"
        }
    ]

    for transaction in transactions:
        response = client.post(
            "/transactions/",
            json=transaction
        )

        assert response.status_code == 201

    response = client.get("/transactions/")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2


def test_filter_transactions_by_category(client):
    transactions = [
        {
            "description": "Mercado",
            "amount": 300,
            "transaction_type": "saida",
            "category": "Alimentação",
            "date": "2026-08-31"
        },
        {
            "description": "Aluguel",
            "amount": 1200,
            "transaction_type": "saida",
            "category": "Moradia",
            "date": "2026-08-31"
        },
        {
            "description": "Restaurante",
            "amount": 100,
            "transaction_type": "saida",
            "category": "Alimentação",
            "date": "2026-08-31"
        }
    ]

    for transaction in transactions:
        response = client.post(
            "/transactions/",
            json=transaction
        )

        assert response.status_code == 201

    response = client.get(
        "/transactions/?category=Alimentação"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2

    for transaction in data:
        assert transaction["category"] == "Alimentação"


def test_filter_transactions_by_category_not_found(client):
    response = client.get(
        "/transactions/?category=CategoriaInexistente"
    )

    assert response.status_code == 200

    data = response.json()

    assert data == []


def test_filter_transactions_by_type_and_category(client):
    transactions = [
        {
            "description": "Mercado",
            "amount": 300,
            "transaction_type": "saida",
            "category": "Alimentação",
            "date": "2026-08-31"
        },
        {
            "description": "Salário",
            "amount": 3000,
            "transaction_type": "entrada",
            "category": "Alimentação",
            "date": "2026-08-31"
        },
        {
            "description": "Aluguel",
            "amount": 1200,
            "transaction_type": "saida",
            "category": "Moradia",
            "date": "2026-08-31"
        }
    ]

    for transaction in transactions:
        response = client.post(
            "/transactions/",
            json=transaction
        )

        assert response.status_code == 201

    response = client.get(
        "/transactions/?transaction_type=saida&category=Alimentação"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["description"] == "Mercado"
    assert data[0]["transaction_type"] == "saida"
    assert data[0]["category"] == "Alimentação"


def test_filter_transactions_by_start_date(client):
    transactions = [
        {
            "description": "Transação antiga",
            "amount": 100,
            "transaction_type": "saida",
            "category": "Teste",
            "date": "2026-07-15"
        },
        {
            "description": "Transação de agosto",
            "amount": 200,
            "transaction_type": "saida",
            "category": "Teste",
            "date": "2026-08-15"
        }
    ]

    for transaction in transactions:
        response = client.post(
            "/transactions/",
            json=transaction
        )

        assert response.status_code == 201

    response = client.get(
        "/transactions/?start_date=2026-08-01"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["description"] == "Transação de agosto"


def test_filter_transactions_by_end_date(client):
    transactions = [
        {
            "description": "Transação de agosto",
            "amount": 200,
            "transaction_type": "saida",
            "category": "Teste",
            "date": "2026-08-15"
        },
        {
            "description": "Transação de setembro",
            "amount": 300,
            "transaction_type": "saida",
            "category": "Teste",
            "date": "2026-09-15"
        }
    ]

    for transaction in transactions:
        response = client.post(
            "/transactions/",
            json=transaction
        )

        assert response.status_code == 201

    response = client.get(
        "/transactions/?end_date=2026-08-31"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["description"] == "Transação de agosto"


def test_filter_transactions_by_date_range(client):
    transactions = [
        {
            "description": "Julho",
            "amount": 100,
            "transaction_type": "saida",
            "category": "Teste",
            "date": "2026-07-15"
        },
        {
            "description": "Agosto",
            "amount": 200,
            "transaction_type": "saida",
            "category": "Teste",
            "date": "2026-08-15"
        },
        {
            "description": "Setembro",
            "amount": 300,
            "transaction_type": "saida",
            "category": "Teste",
            "date": "2026-09-15"
        }
    ]

    for transaction in transactions:
        response = client.post(
            "/transactions/",
            json=transaction
        )

        assert response.status_code == 201

    response = client.get(
        "/transactions/?start_date=2026-08-01&end_date=2026-08-31"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["description"] == "Agosto"

def test_category_summary(client):
    transactions = [
        {
            "description": "Mercado",
            "amount": 300,
            "transaction_type": "saida",
            "category": "Alimentação",
            "date": "2026-08-31"
        },
        {
            "description": "Restaurante",
            "amount": 100,
            "transaction_type": "saida",
            "category": "Alimentação",
            "date": "2026-08-31"
        },
        {
            "description": "Aluguel",
            "amount": 1200,
            "transaction_type": "saida",
            "category": "Moradia",
            "date": "2026-08-31"
        },
        {
            "description": "Salário",
            "amount": 3000,
            "transaction_type": "entrada",
            "category": "Trabalho",
            "date": "2026-08-31"
        }
    ]

    for transaction in transactions:
        response = client.post(
            "/transactions/",
            json=transaction
        )

        assert response.status_code == 201

    response = client.get(
        "/transactions/summary/category"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2

    assert data[0]["category"] == "Alimentação"
    assert data[0]["total"] == "400.00"

    assert data[1]["category"] == "Moradia"
    assert data[1]["total"] == "1200.00"


def test_category_summary_without_transactions(client):
    response = client.get(
        "/transactions/summary/category"
    )

    assert response.status_code == 200

    data = response.json()

    assert data == []

def test_read_root(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Bem-vindo à trackingFin API!"
    }

def test_transaction_summary(client):
    transactions = [
        {
            "description": "Salário",
            "amount": 3000,
            "transaction_type": "entrada",
            "category": "Trabalho",
            "date": "2026-08-31"
        },
        {
            "description": "Aluguel",
            "amount": 1200,
            "transaction_type": "saida",
            "category": "Moradia",
            "date": "2026-08-31"
        }
    ]

    for transaction in transactions:
        response = client.post(
            "/transactions/",
            json=transaction
        )

        assert response.status_code == 201

    response = client.get("/transactions/summary")

    assert response.status_code == 200

    data = response.json()

    assert data["total_entradas"] == "3000.00"
    assert data["total_saidas"] == "1200.00"
    assert data["saldo"] == "1800.00"