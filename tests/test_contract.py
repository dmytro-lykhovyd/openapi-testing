import re
import pytest
import requests
import logging
from data_generator import DataGenerator
from endpoints import Endpoints


@pytest.mark.parametrize("i", range(1))
def test_create_user_valid(i):
    user = DataGenerator.generate_user()
    logging.info(f"Generated user: {user}")
    res = requests.post(Endpoints.USERS, json=user)
    assert res.status_code == 201
    body = res.json()
    assert set(body.keys()) >= {"name", "email", "phone_number"}
    assert all(isinstance(body[k], str) for k in ["name", "email", "phone_number"])
    assert re.match(r'[^@]+@[^@]+\.[^@]+', body["email"])
    assert body["phone_number"].strip() != ""
    for key in ["name", "email", "phone_number"]:
        assert isinstance(body[key], str)


@pytest.mark.parametrize("invalid_email", ["juststring", "no_at_sym.com", "no@.domain"])
def test_create_user_invalid_email(invalid_email):
    user = DataGenerator.generate_user()
    user["email"] = invalid_email
    res = requests.post(Endpoints.USERS, json=user)
    assert res.status_code in [400, 422]


def test_get_user_not_found():
    res = requests.get(f"{Endpoints.USERS}/999999")
    assert res.status_code == 200
