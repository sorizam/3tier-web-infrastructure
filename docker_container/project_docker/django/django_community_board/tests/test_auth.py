import pytest


@pytest.mark.django_db
def test_login_with_invalid_credentials(client):
    response = client.post(
        "/login",
        {
            "email": "invalid_user@example.com",
            "password": "wrong_password",
        },
    )

    # 로그인 실패 시 로그인 페이지가 정상적으로 반환되는지 확인
    assert response.status_code == 200

    # 로그인에 성공하지 않았는지 확인
    assert "_auth_user_id" not in client.session