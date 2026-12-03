
import pytest


@pytest.mark.django_db
def test_main_returns_200(client):
    response = client.get("/")
    assert response.status_code == 200


@pytest.mark.django_db
def test_login_page_returns_200(client):
    response = client.get("/login")
    assert response.status_code == 200


@pytest.mark.django_db
def test_signup_page_returns_200(client):
    response = client.get("/signup")
    assert response.status_code == 200


@pytest.mark.django_db
def test_attendance_list_returns_200(client):
    response = client.get("/attendance")
    assert response.status_code == 200
