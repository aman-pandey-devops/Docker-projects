from app import app
from unittest.mock import patch

client = app.test_client()


def test_home():
    with patch("app.get_db_connection") as mock_db:

        mock_db.return_value.cursor.return_value.fetchall.return_value = [
            (1, "Test Note")
        ]

        response = client.get("/")

        assert response.status_code == 200


def add(a, b):
    return a + b


def test_add():
    assert add(2, 3) == 10
