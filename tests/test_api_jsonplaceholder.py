import requests
from utils.logger import get_logger

logger = get_logger("test_api_jsonplaceholder")
BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_lista_posts():
    logger.info("API GET /posts - validando listado de publicaciones")
    response = requests.get(f"{BASE_URL}/posts", timeout=10)

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 100
    assert {"userId", "id", "title", "body"}.issubset(data[0].keys())
    logger.info("GET /posts validado correctamente (200 OK)")


def test_post_crear_recurso():
    logger.info("API POST /posts - creando nuevo post")
    payload = {
        "title": "Prueba automatizada QA",
        "body": "Contenido generado desde framework Pytest + Requests",
        "userId": 1,
    }
    response = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)

    assert response.status_code == 201
    body = response.json()
    assert body["title"] == payload["title"]
    assert body["body"] == payload["body"]
    assert body["userId"] == payload["userId"]
    assert "id" in body
    logger.info(f"POST /posts creado con ID {body['id']}")


def test_delete_eliminar_recurso():
    logger.info("API DELETE /posts/1 - eliminando recurso")
    response = requests.delete(f"{BASE_URL}/posts/1", timeout=10)

    assert response.status_code == 200
    logger.info("DELETE /posts/1 validado correctamente")


def test_get_recurso_inexistente_404():
    logger.info("API GET /posts/99999 - validando escenario de error 404")
    response = requests.get(f"{BASE_URL}/posts/99999", timeout=10)

    assert response.status_code == 404
    assert response.json() == {}
    logger.info("Escenario negativo 404 validado")


def test_flujo_encadenado_post_y_get():
    logger.info("API Flujo encadenado: crear post y consultar usuario asociado")
    payload = {"title": "Flujo encadenado", "body": "Test API", "userId": 2}
    create_resp = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)
    assert create_resp.status_code == 201

    created_user_id = create_resp.json()["userId"]
    user_resp = requests.get(f"{BASE_URL}/users/{created_user_id}", timeout=10)
    assert user_resp.status_code == 200
    assert user_resp.json()["id"] == created_user_id
    logger.info("Flujo encadenado validado correctamente")