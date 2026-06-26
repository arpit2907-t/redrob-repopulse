# test_auth_service.py
import pytest
from auth_service import AuthenticationService

def test_successful_login():
    service = AuthenticationService()
    assert service.login_user("arpit@example.com", "securepassword123") == True

def test_failed_login():
    service = AuthenticationService()
    assert service.login_user("arpit@example.com", "wrong_password") == False
