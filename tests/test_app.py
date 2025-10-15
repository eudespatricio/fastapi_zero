from http import HTTPStatus

from fastapi.testclient import TestClient

from fastapi_zero.app import app


def test_root_deve_retornar_ola_mundo():
    """
    Esse teste tem 3 estapas (AAA)
    - A: Arrenge (preparar)
    - A: Act (agir, executar (o SUT))
    - A: Assert (afirmar, garantir que o resultado é o esperado)
    """
    # arrange
    client = TestClient(app)

    # act
    response = client.get('/')

    # assert
    assert response.json() == {'message': 'Hello World'}
    assert response.status_code == HTTPStatus.OK
