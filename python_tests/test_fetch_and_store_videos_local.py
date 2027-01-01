import unittest
from unittest.mock import MagicMock
from python_scripts.fetch_and_store_videos_local import (
    get_uploads_playlist_id,
    fetch_channel_details,
    fetch_playlist_items,
    extract_videos,
)

MOCK_CHANNEL_RESPONSE = {
    "items": [
        {
            "contentDetails": {
                "relatedPlaylists": {
                    "uploads": "UUxyz_swarperfect123"
                }
            }
        }
    ]
}

MOCK_PLAYLIST_RESPONSE = {
    "items": [
        {
            "snippet": {
                "resourceId": {"videoId": "anqBKrsfjUc"},
                "title": "Roj Roj Aankhon Tale | Song by Amit Kumar and Asha Bhosle | SwarPerfect Karaoke | Centered",
                "description": "SwarPerfect Karaoke - Centered\n\nSong: Roj Roj Aankhon Tale\nSingers: Amit Kumar and Asha Bhosle",
                "thumbnails": {"high": {"url": "https://i.ytimg.com/vi/anqBKrsfjUc/hqdefault.jpg"}},
                "publishedAt": "2026-06-03T15:45:39Z"
            }
        },
        {
            "snippet": {
                "resourceId": {"videoId": "5BYbVzdjb-Y"},
                "title": "Tumse Milna Lyrical Video | Tere Naam | SwarPerfect Karaoke",
                "description": "Song - Tumse Milna\nFilm - Tere Naam\nSinger - Udit Narayan, Alka Yagnik",
                "thumbnails": {"high": {"url": "https://i.ytimg.com/vi/5BYbVzdjb-Y/hqdefault.jpg"}},
                "publishedAt": "2026-05-29T15:16:14Z"
            }
        },
        {
            "snippet": {
                "resourceId": {"videoId": "tF3tWtAiThg"},
                "title": "Gehra Hua - wave pitch mixed antra1",
                "description": "",
                "thumbnails": {"high": {"url": "https://i.ytimg.com/vi/tF3tWtAiThg/hqdefault.jpg"}},
                "publishedAt": "2026-05-29T15:06:03Z"
            }
        }
    ]
} 

# UNIT TESTS: test the individual components of the 
# fetch_and_store_videos_local.py script

class TestGetUploadsPlaylistId(unittest.TestCase):

    def test_returns_playlist_id(self):
        playlist_id = get_uploads_playlist_id(MOCK_CHANNEL_RESPONSE)
        self.assertEqual(playlist_id, "UUxyz_swarperfect123")

    def test_empty_items_returns_none(self):
        self.assertIsNone(get_uploads_playlist_id({"items": []}))

    def test_missing_items_key_returns_none(self):
        self.assertIsNone(get_uploads_playlist_id({}))


class TestExtractVideos(unittest.TestCase):

    def test_returns_correct_count(self):
        result = extract_videos(MOCK_PLAYLIST_RESPONSE)
        self.assertEqual(len(result), 3)

    def test_fields_are_correct(self):
        result = extract_videos(MOCK_PLAYLIST_RESPONSE)
        first = result[0]
        self.assertEqual(first["video_id"], "anqBKrsfjUc")
        self.assertEqual(first["title"], "Roj Roj Aankhon Tale | Song by Amit Kumar and Asha Bhosle | SwarPerfect Karaoke | Centered")
        self.assertEqual(first["thumbnail_url"], "https://i.ytimg.com/vi/anqBKrsfjUc/hqdefault.jpg")
        self.assertEqual(first["publish_date"], "2026-06-03T15:45:39Z")

    def test_empty_description_allowed(self):
        result = extract_videos(MOCK_PLAYLIST_RESPONSE)
        self.assertEqual(result[2]["description"], "")

    def test_empty_items_returns_empty_list(self):
        self.assertEqual(extract_videos({"items": []}), [])

    def test_missing_items_key_returns_empty_list(self):
        self.assertEqual(extract_videos({}), [])


class TestFetchChannelDetails(unittest.TestCase):

    def test_returns_response(self):
        mock_youtube = MagicMock()
        mock_youtube.channels().list().execute.return_value = MOCK_CHANNEL_RESPONSE
        result = fetch_channel_details(mock_youtube, "UCxyz_swarperfect123")
        self.assertEqual(result, MOCK_CHANNEL_RESPONSE)

    def test_returns_empty_dict_on_error(self):
        mock_youtube = MagicMock()
        mock_youtube.channels().list().execute.side_effect = Exception("API error")
        result = fetch_channel_details(mock_youtube, "UCxyz_swarperfect123")
        self.assertEqual(result, {})


class TestFetchPlaylistItems(unittest.TestCase):

    def test_returns_response(self):
        mock_youtube = MagicMock()
        mock_youtube.playlistItems().list().execute.return_value = MOCK_PLAYLIST_RESPONSE
        result = fetch_playlist_items(mock_youtube, "UUxyz_swarperfect123")
        self.assertEqual(result, MOCK_PLAYLIST_RESPONSE)

    def test_returns_empty_dict_on_error(self):
        mock_youtube = MagicMock()
        mock_youtube.playlistItems().list().execute.side_effect = Exception("quota exceeded")
        result = fetch_playlist_items(mock_youtube, "UUxyz_swarperfect123")
        self.assertEqual(result, {})

# MAIN FUNCTION
if __name__ == "__main__":
    unittest.main()
