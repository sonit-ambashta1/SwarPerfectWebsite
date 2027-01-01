# Local dev script for exploring YouTube API responses. Fetches only the
# first 50 results (no pagination) and writes raw JSON files for inspection.
# No keyword filtering is applied. For the full Lambda version, see
# fetch_and_store_videos.py.

import json
import os
from googleapiclient.discovery import build
from dotenv import load_dotenv

load_dotenv()


def build_youtube_client(api_key):
    return build("youtube", "v3", developerKey=api_key)


def fetch_channel_details(youtube, channel_id):
    try:
        return youtube.channels().list(
            part="contentDetails",
            id=channel_id
        ).execute()
    except Exception as e:
        print(type(e))
        print(f"Error fetching channel details: {e}")
        return {}


def get_uploads_playlist_id(channel_response):
    items = channel_response.get("items", [])
    if not items:
        return None
    return (
        items[0]
        .get("contentDetails", {})
        .get("relatedPlaylists", {})
        .get("uploads")
    )


def fetch_playlist_items(youtube, playlist_id):
    try:
        return youtube.playlistItems().list(
            part="snippet",
            playlistId=playlist_id,
            maxResults=50
        ).execute()
    except Exception as e:
        print(type(e))
        print(f"Error fetching videos: {e}")
        return {}


def extract_videos(playlist_response):
    videos = []
    for item in playlist_response.get("items", []):
        videos.append({
            "video_id": item["snippet"]["resourceId"]["videoId"],
            "title": item["snippet"]["title"],
            "description": item["snippet"]["description"],
            "thumbnail_url": item["snippet"]["thumbnails"]["high"]["url"],
            "publish_date": item["snippet"]["publishedAt"]
        })
    return videos


if __name__ == "__main__":
    youtube = build_youtube_client(os.getenv("YOUTUBE_API_KEY"))

    channel_response = fetch_channel_details(youtube, os.getenv("YOUTUBE_CHANNEL_ID"))
    with open("channel_details.json", "w") as f:
        json.dump(channel_response, f, indent=4)

    playlist_id = get_uploads_playlist_id(channel_response)
    playlist_response = fetch_playlist_items(youtube, playlist_id)
    with open("videos_raw.json", "w") as f:
        json.dump(playlist_response, f, indent=4)

    videos = extract_videos(playlist_response)
    frontend_public = os.path.join(os.path.dirname(__file__), "..", "swar-perfect-website", "public")
    with open(os.path.join(frontend_public, "videos.json"), "w") as f:
        json.dump(videos, f, indent=4)
