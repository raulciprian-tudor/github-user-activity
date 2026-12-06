from github_activity.github_service import get_events


def main() -> None:
    username = input("Enter your username: ").strip().lower()

    events = get_events(username) or []

    print(f"Events for user '{username}':")
    for event in events:
        event_type = event["type"]
        repo_name = event["repo"]["name"]
        print(f"- {event_type} in {repo_name}")


if __name__ == "__main__":
    main()
