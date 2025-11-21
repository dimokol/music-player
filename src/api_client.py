"""TIDAL API client wrapper"""

import tidalapi
from typing import List, Optional
from .auth import TidalAuth


class TidalClient:
    """Wrapper around tidalapi for easier interaction with TIDAL's services"""

    def __init__(self, auth: Optional[TidalAuth] = None):
        """
        Initialize TIDAL client

        Args:
            auth: TidalAuth instance. If None, will create a new one and try to load session
        """
        if auth is None:
            auth = TidalAuth()
            if not auth.load_session():
                raise Exception("No valid session found. Please run auth.py first to authenticate.")

        self.auth = auth
        self.session = auth.get_session()

        if not self.session.check_login():
            raise Exception("Session is not authenticated. Please run auth.py to authenticate.")

    def get_user_info(self):
        """
        Get current user information

        Returns:
            dict: User information
        """
        user = self.session.user
        if user:
            return {
                'id': user.id,
                'username': getattr(user, 'username', None),
                'first_name': getattr(user, 'first_name', None),
                'last_name': getattr(user, 'last_name', None),
                'email': getattr(user, 'email', None),
                'country': getattr(user, 'country', None),
            }
        return None

    def search(self, query: str, limit: int = 10):
        """
        Search for tracks, albums, artists, and playlists

        Args:
            query: Search query string
            limit: Maximum number of results per category

        Returns:
            dict: Search results categorized by type
        """
        results = self.session.search(query, limit=limit)

        return {
            'tracks': results.get('tracks', []),
            'albums': results.get('albums', []),
            'artists': results.get('artists', []),
            'playlists': results.get('playlists', [])
        }

    def get_track(self, track_id: int):
        """
        Get track information by ID

        Args:
            track_id: TIDAL track ID

        Returns:
            tidalapi.Track: Track object
        """
        return self.session.track(track_id)

    def get_album(self, album_id: int):
        """
        Get album information by ID

        Args:
            album_id: TIDAL album ID

        Returns:
            tidalapi.Album: Album object
        """
        return self.session.album(album_id)

    def get_artist(self, artist_id: int):
        """
        Get artist information by ID

        Args:
            artist_id: TIDAL artist ID

        Returns:
            tidalapi.Artist: Artist object
        """
        return self.session.artist(artist_id)

    def get_user_playlists(self):
        """
        Get current user's playlists

        Returns:
            list: List of playlist objects
        """
        if self.session.user:
            return self.session.user.playlists()
        return []

    def get_favorites(self):
        """
        Get user's favorite tracks

        Returns:
            list: List of favorite tracks
        """
        if self.session.user:
            return self.session.user.favorites.tracks()
        return []

    def get_track_url(self, track_id: int):
        """
        Get streaming URL for a track

        Args:
            track_id: TIDAL track ID

        Returns:
            str: Streaming URL
        """
        track = self.get_track(track_id)
        return track.get_url() if track else None

    def get_quality_info(self):
        """
        Get current audio quality settings

        Returns:
            dict: Quality information
        """
        config = self.session.config
        return {
            'quality': config.quality,
            'video_quality': config.video_quality
        }


def main():
    """Test the API client"""
    try:
        client = TidalClient()

        print("=== TIDAL API Client Test ===\n")

        # Get user info
        print("User Information:")
        user_info = client.get_user_info()
        if user_info:
            for key, value in user_info.items():
                print(f"  {key}: {value}")

        # Get quality info
        print("\nAudio Quality:")
        quality = client.get_quality_info()
        for key, value in quality.items():
            print(f"  {key}: {value}")

        print("\n✓ API client is working correctly!")

    except Exception as e:
        print(f"✗ Error: {e}")


if __name__ == "__main__":
    main()
