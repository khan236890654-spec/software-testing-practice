import sys
from pathlib import Path
from api.pet_api import create_pet
import pytest

sys.path.insert(0, str(Path(__file__).parent))

@pytest.fixture(scope="module")
def pet_ready():
    pet = {"id": 888001, "name": "mypet", "photoUrls": [], "status": "available"}
    create_pet(pet)
    return pet