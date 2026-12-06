import requests


def get_events(username):
    url = f"https://api.github.com/users/{username}/events"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            events = response.json()
            return events

    except requests.exceptions.RequestException as e:
        print("Error:", e)
        return None
