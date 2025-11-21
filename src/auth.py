"""Authentication module for TIDAL API"""

import tidalapi
import json
import os
from pathlib import Path


class TidalAuth:
    """Handles TIDAL authentication and session management"""

    def __init__(self, session_file="tidal_session.json"):
        """
        Initialize TIDAL authentication

        Args:
            session_file: Path to store the session credentials
        """
        self.session = tidalapi.Session()
        self.session_file = Path(session_file)

    def login(self):
        """
        Perform OAuth login to TIDAL

        Returns:
            bool: True if login successful, False otherwise
        """
        print("Starting TIDAL OAuth login...")
        print("A link will be displayed. Please open it in your browser and log in.")
        print()

        # Use OAuth simple login for easier authentication
        login_result = self.session.login_oauth_simple()

        if login_result:
            print("\n✓ Login successful!")
            self._save_session()
            return True
        else:
            print("\n✗ Login failed")
            return False

    def load_session(self):
        """
        Load existing session from file

        Returns:
            bool: True if session loaded successfully, False otherwise
        """
        if not self.session_file.exists():
            print(f"No session file found at {self.session_file}")
            return False

        try:
            with open(self.session_file, 'r') as f:
                session_data = json.load(f)

            # Load the session
            if self.session.load_oauth_session(
                session_data.get('token_type'),
                session_data.get('access_token'),
                session_data.get('refresh_token'),
                session_data.get('expiry_time')
            ):
                print("✓ Session loaded successfully")
                return True
            else:
                print("✗ Failed to load session")
                return False

        except Exception as e:
            print(f"✗ Error loading session: {e}")
            return False

    def _save_session(self):
        """Save current session to file"""
        try:
            session_data = {
                'token_type': self.session.token_type,
                'access_token': self.session.access_token,
                'refresh_token': self.session.refresh_token,
                'expiry_time': self.session.expiry_time.isoformat() if self.session.expiry_time else None
            }

            with open(self.session_file, 'w') as f:
                json.dump(session_data, f, indent=2)

            print(f"✓ Session saved to {self.session_file}")

        except Exception as e:
            print(f"✗ Error saving session: {e}")

    def is_authenticated(self):
        """
        Check if currently authenticated

        Returns:
            bool: True if authenticated, False otherwise
        """
        return self.session.check_login()

    def get_session(self):
        """
        Get the TIDAL session object

        Returns:
            tidalapi.Session: The authenticated session
        """
        return self.session


def main():
    """Main function for interactive authentication"""
    auth = TidalAuth()

    # Try to load existing session first
    if auth.load_session():
        if auth.is_authenticated():
            print("\nYou are already authenticated!")
            print(f"User: {auth.get_session().user.first_name if auth.get_session().user else 'Unknown'}")
            return

    # If no valid session, perform new login
    print("\nNo valid session found. Starting new login...")
    if auth.login():
        print("\nAuthentication complete! You can now use the music player.")
    else:
        print("\nAuthentication failed. Please try again.")


if __name__ == "__main__":
    main()
