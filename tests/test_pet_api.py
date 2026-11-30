import pytest



from api.pet_api import get_pet, create_pet, delete_pet

# L2 协议层 | 测状态码 | 有效等价类
def test_get_pet_success(pet_ready):
    r = get_pet(888001)
    assert r.status_code == 200

# L2 业务层 | 测返回值 | 有效等价类
def test_get_pet_returns_correct_id(pet_ready):
    r = get_pet(888001)
    assert r.json()["id"] == 888001

# L2 业务层 | 测返回值 | 有效等价类
def test_get_pet_returns_correct_name(pet_ready):
    r = get_pet(888001)
    assert r.json()["name"] == "mypet"

# L2 协议层 | 状态码 | 无效等价类（id 不存在）
def test_get_pet_not_found():
    r = get_pet(999999999999)
    assert r.status_code == 404

# L2 业务层 | 响应体 message | 无效等价类（id 不存在）
def test_get_pet_returns_error_message():
    r = get_pet(999999999999)
    assert r.json()["message"] == "Pet not found"

# L2 请求体 | 必填字段缺失 | 无效等价类
@pytest.mark.xfail(reason="已知缺陷：必填字段不是必填，")
def test_create_pet_without_name():
    r = create_pet({"id": 999001})
    try:
        assert r.status_code == 400
    finally:
        delete_pet(999001)