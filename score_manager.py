import json
import os
score_file = ("best_scores.json")

def load_scores():
    """
    Load best scores from JSON file.
    Returns:
        dict: {level: {"player": str, "attempts": int, "time": float}}
    """

    if not os.path.exists(score_file):
        return {}
    try:
        with open(score_file, "r") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except json.JSONDecodeError:
        return {}

def save_scores(data):
    """
    Persist the best scores to JSON.
    """
    with open(score_file, "w") as f:
        json.dump(data, f, indent=2)

def update_score(player_name, level, attempts, time_elapsed):
    """
    Update best score for a level if the new result is better.
    """
    scores = load_scores()
    if level not in scores or is_better_score(scores[level], attempts, time_elapsed):
        scores[level] = {
            "player": player_name,
            "attempts": attempts,
            "time": time_elapsed
        }
        save_scores(scores)

def is_better_score(existing_score, new_attempts, new_time):
    """
    Better = fewer attempts: if equal, faster time.
    """
    if new_attempts < existing_score["attempts"]:
        return True
    if new_attempts == existing_score["attempts"]:
        return new_time < existing_score["time"]
    return False

def get_better_score(level):
    """
    Return best score dict for the level or None.
    """
    scores = load_scores()
    return scores.get(level)