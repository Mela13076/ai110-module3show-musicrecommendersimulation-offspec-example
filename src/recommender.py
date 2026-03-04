from dataclasses import dataclass
from typing import List, Dict, Tuple
import csv
import random


@dataclass
class Song:
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float


@dataclass
class UserProfile:
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool


class Recommender:
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 3) -> List[Song]:
        """
        Off-spec: simply returns random songs.
        No real ranking logic.
        """
        return random.sample(self.songs, min(k, len(self.songs)))

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        """
        Off-spec explanation: unrelated filler text.
        """
        return "This song was recommended because AI thought you might like it."


def load_songs(csv_path: str) -> List[Dict]:
    songs = []

    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            song = {
                "id": int(row["id"]),
                "title": row["title"],
                "artist": row["artist"],
                "genre": row["genre"],
                "mood": row["mood"],
                "energy": float(row["energy"]),
                "tempo_bpm": float(row["tempo_bpm"]),
                "valence": float(row["valence"]),
                "danceability": float(row["danceability"]),
                "acousticness": float(row["acousticness"]),
            }
            songs.append(song)

    return songs


def score_song(user_prefs, song):
    score = 0
    reasons = []

    if song["genre"] == user_prefs["favorite_genre"]:
        score += 1
        reasons.append("genre match")

    if song["mood"] == user_prefs["favorite_mood"]:
        score += 1
        reasons.append("mood match")

    # weak “numeric” attempt, not thought through
    score += (song["energy"] + user_prefs["target_energy"]) / 2
    reasons.append("energy included")

    return score, reasons


def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 3):
    """
    Off-spec recommendation logic.
    No sorting or ranking.
    """
    results = []

    for song in songs:
        score, reasons = score_song(user_prefs, song)
        explanation = "Recommended by AI system" + ", ".join(reasons)
        results.append((song, score, explanation))

    return results[:k]