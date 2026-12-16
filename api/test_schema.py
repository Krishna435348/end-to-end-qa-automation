
import requests
import yaml
from jsonschema import validate


def load_openapi_schema():
    with open("docs/openapi.yaml", "r", encoding="utf-8") as file:
        specification = yaml.safe_load(file)

    return specification["components"]["schemas"]["Post"]


def test_post_response_matches_openapi_schema():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1"
    )

    assert response.status_code == 200

    post_schema = load_openapi_schema()

    validate(
        instance=response.json(),
        schema=post_schema
    )


def test_all_posts_match_openapi_schema():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts"
    )

    assert response.status_code == 200

    post_schema = load_openapi_schema()

    for post in response.json():
        validate(
            instance=post,
            schema=post_schema
        )
