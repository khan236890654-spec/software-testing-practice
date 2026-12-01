import requests

from api.pet_api import get_pet


def test_pet_myself():
    r = get_pet(999999999999)
    assert r.status_code == 404