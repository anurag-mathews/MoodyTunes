import os
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import requests
from io import BytesIO
import re

load_dotenv()

# Set your credentials (or use environment variables)
CLIENT_ID = os.getenv('CLIENT_ID')
CLIENT_SECRET = os.getenv('CLIENT_SECRET')

# Use Client Credentials (NO REDIRECT URI NEEDED!)
sp = spotipy.Spotify(
    client_credentials_manager=SpotifyClientCredentials(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET
    )
)

def search_song(song_title, artist):
    """Search for a song on Spotify"""
    query = f"track:{song_title} artist:{artist}"
    # Clean query from strange characters that wouldn't search on Spotify
    query = re.sub(r'[^\w\s:]', '', query)
    print("Query: ", query)
    results = sp.search(q=query, type='track', limit=1)
    
    if results['tracks']['items']:
        track = results['tracks']['items'][0]
        track_id = track['id']
        return track_id
    return None


# Test it
if __name__ == "__main__":
    track, results = search_song("Goosebumps", "Travis Scott")
    print("Track: ", track)
    if track:
        print(f"✅ Found: {track['name']}")
        print(f"🎵 Preview: {track['preview_url']}")
        print(f"🔗 Spotify URL: {track['spotify_url']}")

