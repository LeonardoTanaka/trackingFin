
from unittest.mock import MagicMock, patch

from app.database import get_db


def test_get_db_returns_session():
    mock_db = MagicMock()

    with patch("app.database.SessionLocal", return_value=mock_db):
        db_generator = get_db()
        db = next(db_generator)

        assert db is mock_db

        db_generator.close()

        mock_db.close.assert_called_once()


def test_get_db_closes_session_after_exception():
    mock_db = MagicMock()

    with patch("app.database.SessionLocal", return_value=mock_db):
        db_generator = get_db()
        next(db_generator)

        try:
            db_generator.throw(RuntimeError("Test exception"))
        except RuntimeError:
            pass

        mock_db.close.assert_called_once()
