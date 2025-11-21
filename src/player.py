"""Music player module - Core playback functionality"""

from typing import Optional
import tidalapi
from .api_client import TidalClient


class MusicPlayer:
    """
    Core music player class

    This will handle playback, queue management, and player state.
    Currently a stub for future implementation.
    """

    def __init__(self, client: Optional[TidalClient] = None):
        """
        Initialize the music player

        Args:
            client: TidalClient instance. If None, will create a new one.
        """
        self.client = client or TidalClient()
        self.current_track = None
        self.queue = []
        self.is_playing = False
        self.volume = 1.0
        self.position = 0

    def play(self, track_id: Optional[int] = None):
        """
        Play a track or resume playback

        Args:
            track_id: TIDAL track ID to play. If None, resumes current track.
        """
        if track_id:
            self.current_track = self.client.get_track(track_id)
            print(f"Playing: {self.current_track.name} - {self.current_track.artist.name}")

        self.is_playing = True
        # TODO: Implement actual audio playback

    def pause(self):
        """Pause playback"""
        self.is_playing = False
        print("Playback paused")

    def stop(self):
        """Stop playback"""
        self.is_playing = False
        self.position = 0
        print("Playback stopped")

    def next_track(self):
        """Skip to next track in queue"""
        if self.queue:
            next_track = self.queue.pop(0)
            self.play(next_track.id)
        else:
            print("No tracks in queue")

    def previous_track(self):
        """Go back to previous track"""
        # TODO: Implement track history
        print("Previous track not implemented yet")

    def add_to_queue(self, track_id: int):
        """
        Add a track to the playback queue

        Args:
            track_id: TIDAL track ID
        """
        track = self.client.get_track(track_id)
        if track:
            self.queue.append(track)
            print(f"Added to queue: {track.name}")

    def clear_queue(self):
        """Clear the playback queue"""
        self.queue = []
        print("Queue cleared")

    def set_volume(self, volume: float):
        """
        Set playback volume

        Args:
            volume: Volume level (0.0 to 1.0)
        """
        self.volume = max(0.0, min(1.0, volume))
        print(f"Volume set to {int(self.volume * 100)}%")

    def get_current_track_info(self):
        """
        Get information about the currently playing track

        Returns:
            dict: Current track information
        """
        if self.current_track:
            return {
                'id': self.current_track.id,
                'name': self.current_track.name,
                'artist': self.current_track.artist.name,
                'album': self.current_track.album.name,
                'duration': self.current_track.duration,
                'is_playing': self.is_playing,
                'position': self.position,
                'volume': self.volume
            }
        return None

    def get_queue_info(self):
        """
        Get information about the current queue

        Returns:
            list: Queue information
        """
        return [
            {
                'id': track.id,
                'name': track.name,
                'artist': track.artist.name
            }
            for track in self.queue
        ]


def main():
    """Test the music player"""
    print("=== Music Player Test ===\n")

    try:
        player = MusicPlayer()
        print("✓ Music player initialized")
        print()
        print("Note: Actual audio playback is not yet implemented.")
        print("This is a basic structure for future development.")

    except Exception as e:
        print(f"✗ Error: {e}")


if __name__ == "__main__":
    main()
