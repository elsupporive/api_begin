"""
Simple Authorization API Tests
"""
import pytest
from api_client import AuthAPI


@pytest.fixture
def api():
    """Create API client"""
    return AuthAPI()


def test_signup_success(api):
    """
    Test: Successfully create new user
    Expected: Status code 200
    """
    # Arrange
    email = "test.user123@example.com"
    name = "Test User"
    password = "Password123"
    
    # Act
    response = api.sign_up(email, name, password)
    
    # Assert
    assert response.status_code == 200
    print(f"Response: {response.text}")


def test_signup_existing_user(api):
    """
    Test: Try to create user with existing email
    Expected: Status code 420
    """
    # Arrange
    email = "existing@example.com"
    name = "Test User"
    password = "Password123"
    
    # Act - create user twice
    api.sign_up(email, name, password)
    response = api.sign_up(email, name, password)
    
    # Assert
    assert response.status_code == 420
    print(f"Response: {response.text}")


def test_signin_wrong_password(api):
    """
    Test: Sign in with wrong password
    Expected: Status code 404
    """
    # Arrange
    email = "test@example.com"
    password = "WrongPassword"
    
    # Act
    response = api.sign_in(email, password)
    
    # Assert
    assert response.status_code == 404
    print(f"Response: {response.text}")