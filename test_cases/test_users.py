import pytest

def test_get_all_users(api_session, base_url):
    """获取所有用户"""
    resp = api_session.get(f"{base_url}/users", timeout=10)
    assert resp.status_code == 200
    assert len(resp.json()) == 10

def test_user_has_valid_email(api_session, base_url):
    """验证用户邮箱格式合法"""
    resp = api_session.get(f"{base_url}/users/1", timeout=10)
    email = resp.json()["email"]
    assert "@" in email
    assert "." in email

def test_user_address_structure(api_session, base_url):
    """验证用户地址数据结构完整"""
    resp = api_session.get(f"{base_url}/users/1", timeout=10)
    address = resp.json()["address"]
    assert "street" in address
    assert "city" in address
    assert "zipcode" in address
    assert "geo" in address