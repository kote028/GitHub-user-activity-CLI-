# GitHub User Activity CLI

A simple command-line application written in Python that fetches and displays the recent public activity of a GitHub user using the GitHub REST API.

This project was built to practice working with command-line arguments, HTTP APIs, JSON data, error handling, and Git/GitHub workflows using only Python's standard library.

## Features

* Accepts a GitHub username from the command line.
* Fetches recent public activity using the GitHub Events API.
* Parses the API's JSON response.
* Displays activity in a readable format.
* Handles invalid GitHub usernames.
* Handles GitHub API and network errors.
* Handles users with no recent activity.
* Supports multiple GitHub event types.
* Uses no external Python libraries for API requests.

## Technologies Used

* Python 3
* GitHub REST API
* Python `urllib`
* Python `json`
* Python `sys`
* Git

## How It Works

The application follows this flow:

```text
GitHub username
       ↓
Command-line argument
       ↓
GitHub REST API
       ↓
JSON response
       ↓
Parse GitHub events
       ↓
Identify event type
       ↓
Format activity
       ↓
Display in terminal
```

The application uses the following GitHub API endpoint:

```text
https://api.github.com/users/<username>/events
```

For example:

```text
https://api.github.com/users/kote028/events
```

## Requirements

You need:

* Python 3
* Internet connection
* A GitHub username to query

No external Python packages are required.

## Installation

Clone the repository:

```bash
git clone git@github.com:kote028/GitHub-user-activity-CLI-.git
```

Move into the project directory:

```bash
cd GitHub-user-activity-CLI-
```

## Usage

Run the application with a GitHub username:

```bash
python github_activity.py <username>
```

For example:

```bash
python github_activity.py kote028
```

Example output:

```text
- Made kote028/FINTECH public
- Pushed changes to kote028/SOURCE-V
```

The exact output depends on the user's recent GitHub activity.

## Supported Events

The application currently handles the following GitHub event types:

| Event              | Display                         |
| ------------------ | ------------------------------- |
| `PushEvent`        | Shows pushed commits or changes |
| `IssuesEvent`      | Shows issue actions             |
| `WatchEvent`       | Shows repository stars          |
| `ForkEvent`        | Shows repository forks          |
| `CreateEvent`      | Shows newly created resources   |
| `PullRequestEvent` | Shows pull request actions      |
| `PublicEvent`      | Shows repositories made public  |

Other event types are handled using a generic fallback message.

## Error Handling

The application handles several common problems.

### Missing username

```bash
python github_activity.py
```

Output:

```text
Usage: python github_activity.py <username>
```

### Invalid GitHub username

```bash
python github_activity.py user-that-does-not-exist
```

Output:

```text
Error: GitHub user not found.
```

### Network failure

If GitHub cannot be reached:

```text
Error: Could not connect to GitHub.
```

### No recent activity

If the API returns an empty list:

```text
No recent activity found.
```

## Project Structure

```text
GitHub-user-activity-CLI-/
├── github_activity.py
├── .gitignore
└── README.md
```

## What I Learned

This project helped me practice:

* Reading command-line arguments using `sys.argv`
* Building dynamic API URLs
* Making HTTP requests using Python's built-in `urllib`
* Working with HTTP status codes
* Handling `HTTPError` and `URLError`
* Parsing JSON using Python's `json` module
* Working with lists and dictionaries
* Accessing nested JSON data
* Using `.get()` safely with dictionaries
* Writing and calling Python functions
* Refactoring code into smaller functions
* Using Git for version control
* Using SSH to connect Git with GitHub

## Future Improvements

Possible improvements include:

* Add more GitHub event types.
* Improve singular/plural wording such as `1 commit` vs `2 commits`.
* Add command-line options for filtering event types.
* Add timestamps to activity.
* Add pagination to retrieve more activity.
* Add caching to reduce API requests.
* Convert the project into an installable CLI command:

```bash
github-activity <username>
```

* Add automated tests.
* Improve terminal formatting.

## License

This project is open source and available under the MIT License.

##Roadmap.sh 
https://roadmap.sh/projects/github-user-activity
