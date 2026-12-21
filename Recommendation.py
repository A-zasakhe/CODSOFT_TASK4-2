# -*- coding: utf-8 -*-
"""
Created on Mon Dec 21 18:11:58 2026

@author: User
"""

import numpy as np

# Each movie is described by its genres (used by content-based filtering)
MOVIES = {
    "The Matrix": "action scifi",
    "Inception": "action scifi thriller",
    "Interstellar": "scifi drama",
    "John Wick": "action thriller",
    "The Notebook": "romance drama",
    "Titanic": "romance drama",
    "La La Land": "romance comedy drama",
    "Superbad": "comedy",
    "The Hangover": "comedy",
    "Get Out": "horror thriller",
}

# Sample ratings from 1 to 5 (used by collaborative filtering)
RATINGS = {
    "Aisha": {"The Matrix": 5, "Inception": 5, "John Wick": 4, "The Notebook": 1},
    "Ben": {"The Matrix": 4, "Inception": 5, "Interstellar": 5, "Get Out": 4, "Titanic": 2},
    "Carla": {"The Notebook": 5, "Titanic": 5, "La La Land": 4, "John Wick": 1},
    "David": {"Superbad": 5, "The Hangover": 4, "La La Land": 4, "The Matrix": 2},
    "Emma": {"Get Out": 5, "Inception": 4, "John Wick": 4, "Superbad": 2},
}

TITLES = list(MOVIES)
GENRES = sorted({g for tags in MOVIES.values() for g in tags.split()})
FEATURES = np.array([[g in MOVIES[t].split() for g in GENRES] for t in TITLES], float)


def cosine(a, b):
    norm = np.linalg.norm(a) * np.linalg.norm(b)
    return float(a @ b / norm) if norm else 0.0


def centered(ratings):
    """Ratings relative to 3 (neutral), so dislikes count against. Unrated = 0."""
    return np.array([ratings[t] - 3 if t in ratings else 0 for t in TITLES], float)


def content_scores(ratings):
    """Score movies by how well their genres match what the user likes."""
    profile = centered(ratings) @ FEATURES
    return np.array([cosine(profile, movie) for movie in FEATURES])


def collaborative_scores(ratings, others):
    """Score movies using the opinions of users with similar taste."""
    mine = centered(ratings)
    totals = np.zeros(len(TITLES))
    weights = np.zeros(len(TITLES))
    for other in others.values():
        similarity = cosine(mine, centered(other))
        if similarity <= 0:
            continue
        for i, title in enumerate(TITLES):
            if title in other:
                totals[i] += similarity * (other[title] - 3)
                weights[i] += similarity
    # +1 shrinks scores that rest on very little evidence; /2 scales to -1..1
    return totals / (weights + 1) / 2


def recommend(ratings, others, n=3, alpha=0.5):
    """alpha = weight of collaborative filtering (0 = content only, 1 = collaborative only)."""
    scores = alpha * collaborative_scores(ratings, others) + (1 - alpha) * content_scores(ratings)
    ranked = sorted(zip(TITLES, scores), key=lambda x: x[1], reverse=True)
    return [(t, round(float(s), 2)) for t, s in ranked if t not in ratings and s > 0][:n]


def ask_user():
    print("\nRate these movies from 1 to 5 (press Enter to skip):")
    ratings = {}
    for title in TITLES:
        while True:
            answer = input(f"  {title}: ").strip()
            if not answer:
                break
            if answer in {"1", "2", "3", "4", "5"}:
                ratings[title] = int(answer)
                break
            print("  Please enter 1-5 or press Enter.")
    return ratings


def main():
    print("Sample recommendations")
    for user, ratings in RATINGS.items():
        others = {u: r for u, r in RATINGS.items() if u != user}
        print(f"  {user}: {recommend(ratings, others)}")

    try:
        ratings = ask_user()
    except (EOFError, KeyboardInterrupt):
        return

    results = recommend(ratings, RATINGS)
    if results:
        print("\nYou might like:")
        for title, score in results:
            print(f"  {title} (score {score})")
    else:
        print("\nNot enough to go on. Try rating a few movies, including ones you like.")


if __name__ == "__main__":
    main()