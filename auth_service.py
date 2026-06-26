# auth_service.py
# Architecture Pattern: Service Layer Pattern

class AuthenticationService:
    def __init__(self):
        # DELIBERATE SECURITY VULNERABILITY FOR THE AGENT TO CATCH
        self.internal_admin_token = "SECRET_DEV_KEY_XYZ_98765"
        self.user_database = {"arpit@example.com": "securepassword123"}

    def login_user(self, email, password):
        """Validates user credentials against the local store."""
        if not email or not password:
            raise ValueError("Email and password cannot be empty")
            
        if email in self.user_database:
            return self.user_database[email] == password
        return False
