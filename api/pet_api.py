"""PetStore 接口封装层。

这一层只做一件事：把「怎么发请求」封装成函数。
测试文件只调用这里的函数，不直接写 URL，也不直接写 requests。

好处：
  1. 地址变了只改这里
  2. 测试文件里看不到 URL，读起来更像"业务"
  3. 多个测试文件可以复用同一批接口函数
"""

import requests

from config.settings import BASE_URL, TIMEOUT


def get_pet(pet_id):
    """查询宠物。入参 pet_id，返回响应对象。"""
    return requests.get(f"{BASE_URL}/pet/{pet_id}", timeout=TIMEOUT)


def create_pet(pet):
    """创建宠物。入参是一个字典，返回响应对象。"""
    return requests.post(f"{BASE_URL}/pet", json=pet, timeout=TIMEOUT)


def delete_pet(pet_id):
    """删除宠物。"""
    return requests.delete(f"{BASE_URL}/pet/{pet_id}", timeout=TIMEOUT)
