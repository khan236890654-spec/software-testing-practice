import requests

BASE = "https://petstore.swagger.io/v2"


def test_pet_myself():
    r =requests.get(f"{BASE}/pet/999999999999", timeout=10)
    assert r.status_code == 404