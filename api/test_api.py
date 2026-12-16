
import requests


BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_all_posts():
    response = requests.get(f"{BASE_URL}/posts")

    assert response.status_code == 200
    assert len(response.json()) > 0


def test_get_single_post():
    response = requests.get(f"{BASE_URL}/posts/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_get_invalid_post():
    response = requests.get(f"{BASE_URL}/posts/999999")

    assert response.status_code == 404


def test_response_structure():
    response = requests.get(f"{BASE_URL}/posts/1")
    data = response.json()

    assert "userId" in data
    assert "id" in data
    assert "title" in data
    assert "body" in data


def test_response_data_types():
    response = requests.get(f"{BASE_URL}/posts/1")
    data = response.json()

    assert isinstance(data["userId"], int)
    assert isinstance(data["id"], int)
    assert isinstance(data["title"], str)
    assert isinstance(data["body"], str)


def test_create_post():
    payload = {
        "title": "QA Automation",
        "body": "Testing API with Pytest",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=payload
    )

    assert response.status_code == 201
    assert response.json()["title"] == "QA Automation"


def test_response_time():
    response = requests.get(f"{BASE_URL}/posts/1")

    assert response.status_code == 200
    assert response.elapsed.total_seconds() < 3
