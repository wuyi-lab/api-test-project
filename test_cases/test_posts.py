import pytest
import requests

# ========== 正向测试用例 ==========

def test_get_all_posts(api_session, base_url):
    """获取所有帖子列表，验证状态码和响应结构"""
    resp = api_session.get(f"{base_url}/posts", timeout=10)
    assert resp.status_code == 200
    posts = resp.json()
    assert len(posts) == 100
    for post in posts:
        assert "id" in post
        assert "title" in post
        assert "body" in post
        assert "userId" in post

def test_get_single_post(api_session, base_url):
    """获取单个帖子，验证具体字段值"""
    resp = api_session.get(f"{base_url}/posts/1", timeout=10)
    assert resp.status_code == 200
    post = resp.json()
    assert post["id"] == 1
    assert post["userId"] == 1
    assert len(post["title"]) > 0

def test_create_post(api_session, base_url):
    """创建新帖子，验证返回的ID"""
    payload = {
        "title": "测试帖子标题",
        "body": "这是测试内容",
        "userId": 1
    }
    resp = api_session.post(f"{base_url}/posts", json=payload, timeout=10)
    assert resp.status_code == 201
    data = resp.json()
    assert data["title"] == "测试帖子标题"
    assert "id" in data

def test_update_post(api_session, base_url):
    """更新帖子，验证字段被正确修改"""
    payload = {"title": "更新后的标题", "body": "更新内容", "userId": 1}
    resp = api_session.put(f"{base_url}/posts/1", json=payload, timeout=10)
    assert resp.status_code == 200
    assert resp.json()["title"] == "更新后的标题"

def test_delete_post(api_session, base_url):
    """删除帖子，验证返回状态码"""
    resp = api_session.delete(f"{base_url}/posts/1", timeout=10)
    assert resp.status_code == 200

# ========== 逆向测试用例 ==========

def test_get_nonexistent_post(api_session, base_url):
    """获取不存在的帖子，验证返回空对象"""
    resp = api_session.get(f"{base_url}/posts/999", timeout=10)
    assert resp.status_code == 404
    assert resp.json() == {}

@pytest.mark.parametrize("invalid_id", ["abc", "!@#", -1, 0])
def test_get_post_invalid_id(api_session, base_url, invalid_id):
    """传入非法ID参数，验证错误处理"""
    resp = api_session.get(f"{base_url}/posts/{invalid_id}", timeout=10)
    assert resp.status_code in [404, 200]

# ========== 性能相关测试 ==========

def test_response_time(api_session, base_url):
    """验证接口响应时间在合理范围内"""
    resp = api_session.get(f"{base_url}/posts/1", timeout=10)
    assert resp.elapsed.total_seconds() < 2.0
    assert resp.status_code == 200