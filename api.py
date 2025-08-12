import requests
from random import randint

def generate_secret_code(length):
    """
    Generate a random secret code for the game.
    Tries to get the code from an external API.
    If the API request fails, falls back to generating random integers locally.
    """
    try:
        response = requests.get(
        "https://www.random.org/integers/",
            params={
                "num": length,
                "min": 0,
                "max": 7,
                "col": 1,
                "base": 10,
                "format": "plain",
                "rnd": "new"
            },
            timeout=3,
        )
        response.raise_for_status()
        secret_code = list(map(int, response.text.strip().split("\n")))
        return secret_code
    except (requests.RequestException, ValueError)  as e:
        print(f"[WARNING] Failed to get code from API: {e}")
        fallback = [randint(0,7) for i in range(length)]
        print(f"[INFO] Fallback code generated.")
        return fallback

