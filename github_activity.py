import sys
from urllib import request
import json
from urllib.error import HTTPError , URLError

def format_push_event(event):
    repo_name = event["repo"]["name"]
    commits = event["payload"].get("commits", [])

    if commits:
        commit_count = len(commits)
        return f"- Pushed {commit_count} commit(s) to {repo_name}"

    return f"- Pushed changes to {repo_name}"

def format_issue_event(event):
    repo_name = event["repo"]["name"]
    action = event["payload"].get("action", "updated")

    return f"- {action.capitalize()} an issue in {repo_name}"

def format_watch_event(event):
    repo_name = event["repo"]["name"]

    return f"- Starred {repo_name}"

def format_fork_event(event):
    repo_name = event["repo"]["name"]

    return f"- Forked {repo_name}"

def format_create_event(event):
    repo_name = event["repo"]["name"]
    ref_type = event["payload"].get("ref_type", "resource")

    return f"- Created a new {ref_type} in {repo_name}"

def format_pull_request_event(event):
    repo_name = event["repo"]["name"]
    action = event["payload"].get("action", "updated")

    return f"- {action.capitalize()} a pull request in {repo_name}"

def format_public_event(event):
    repo_name = event["repo"]["name"]

    return f"- Made {repo_name} public"


if len(sys.argv) != 2:
    print("Usage: python github_activity.py <username>")
    sys.exit(1)

username = sys.argv[1]

api_url = f"https://api.github.com/users/{username}/events"

try:
    response = request.urlopen(api_url)
    data = response.read().decode("utf-8")
    events = json.loads(data)

except HTTPError as error:
    if error.code == 404:
        print("Error: GitHub user not found.")
    else:
        print(f"Error: GitHub API returned status {error.code}.")

except URLError as error:
    print("Error: Could not connect to GitHub.")
    sys.exit(1)

    sys.exit(1)

if not events:
    print("No recent activity found.")
    sys.exit(0)


def format_event(event):
    event_type = event["type"]

    if event_type == "PushEvent":
        return format_push_event(event)

    elif event_type == "IssuesEvent":
        return format_issue_event(event)

    elif event_type == "WatchEvent":
        return format_watch_event(event)

    elif event_type == "ForkEvent":
        return format_fork_event(event)

    elif event_type == "CreateEvent":
        return format_create_event(event)

    elif event_type == "PullRequestEvent":
        return format_pull_request_event(event)

    elif event_type == "PublicEvent":
        return format_public_event(event)

    else:
        repo_name = event["repo"]["name"]
        return f"- {event_type} in {repo_name}"

for event in events:
    message = format_event(event)
    print(message)



