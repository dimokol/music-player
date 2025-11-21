"""Test script to verify TIDAL API connection"""

import sys
from src.api_client import TidalClient


def test_connection():
    """Test the TIDAL API connection"""
    print("=" * 50)
    print("TIDAL API Connection Test")
    print("=" * 50)
    print()

    try:
        # Initialize client
        print("1. Initializing TIDAL client...")
        client = TidalClient()
        print("   ✓ Client initialized successfully")
        print()

        # Test user info
        print("2. Fetching user information...")
        user_info = client.get_user_info()
        if user_info:
            print("   ✓ User info retrieved:")
            print(f"     - Name: {user_info.get('first_name', 'N/A')} {user_info.get('last_name', '')}")
            print(f"     - Country: {user_info.get('country', 'N/A')}")
            print(f"     - User ID: {user_info.get('id', 'N/A')}")
        else:
            print("   ⚠ Could not retrieve user info")
        print()

        # Test quality settings
        print("3. Checking audio quality settings...")
        quality = client.get_quality_info()
        print(f"   ✓ Audio Quality: {quality.get('quality', 'N/A')}")
        print()

        # Test search functionality
        print("4. Testing search functionality...")
        search_query = "Daft Punk"
        results = client.search(search_query, limit=3)

        if results['tracks']:
            print(f"   ✓ Search working! Found {len(results['tracks'])} tracks for '{search_query}'")
            print("   Sample results:")
            for i, track in enumerate(results['tracks'][:3], 1):
                print(f"     {i}. {track.name} - {track.artist.name}")
        else:
            print("   ⚠ Search returned no results")
        print()

        # Test playlist retrieval
        print("5. Fetching user playlists...")
        playlists = client.get_user_playlists()
        if playlists:
            print(f"   ✓ Found {len(playlists)} playlists")
            if len(playlists) > 0:
                print("   First few playlists:")
                for i, playlist in enumerate(playlists[:3], 1):
                    print(f"     {i}. {playlist.name} ({playlist.num_tracks} tracks)")
        else:
            print("   ℹ No playlists found (this is normal for new accounts)")
        print()

        # Success summary
        print("=" * 50)
        print("✓ All tests passed!")
        print("=" * 50)
        print()
        print("Your TIDAL API connection is working correctly.")
        print("You can now proceed with building your music player!")
        print()

        return True

    except Exception as e:
        print()
        print("=" * 50)
        print("✗ Connection test failed")
        print("=" * 50)
        print(f"\nError: {e}")
        print()
        print("Please make sure you have:")
        print("1. Installed dependencies: pip install -r requirements.txt")
        print("2. Authenticated with TIDAL: python src/auth.py")
        print()

        return False


if __name__ == "__main__":
    success = test_connection()
    sys.exit(0 if success else 1)
