import pytest
import requests
from config.config import BASE_URL, TIMEOUT

@pytest.fixture
def api_session():
    """创建requests会话，统一管理请求"""
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json"})
    yield session
    session.close()

@pytest.fixture
def base_url():
    """返回API基础地址"""
    return BASE_URL