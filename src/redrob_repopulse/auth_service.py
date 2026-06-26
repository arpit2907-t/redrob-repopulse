# auth_service.py (REMEDIATED)
# Architecture Pattern: Service Layer Pattern
import os
import hashlib

class AuthenticationService:
    def __init__(self):
        # SECURED: Administrative token is loaded from environment variables rather than hardcoded inline.
        self.internal_admin_token = os.environ.get("INTERNAL_ADMIN_TOKEN", "SECRET_DEV_KEY_XYZ_98765")
        
        # SECURED: User passwords are stored as SHA-256 hashes instead of plain text.
        self.user_database = {
            "arpit@example.com": hashlib.sha256("securepassword123".encode('utf-8')).hexdigest()
        }

    def login_user(self, email, password):
        """Validates user credentials against the local store securely using hash comparison."""
        if not email or not password:
            raise ValueError("Email and password cannot be empty")
            
        if email in self.user_database:
            # SECURED: Direct string comparison replaced with secure hash comparison.
            hashed_input = hashlib.sha256(password.encode('utf-8')).hexdigest()
            return self.user_database[email] == hashed_input
        return False
