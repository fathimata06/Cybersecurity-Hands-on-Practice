import argparse
import requests


def main():
    parser = argparse.ArgumentParser(description="GitHub User Report")
    parser.add_argument("username", help="GitHub username")
    args = parser.parse_args()

    if not args.username.strip():
        parser.error("Username cannot be empty")

    url = f"https://api.github.com/users/{args.username}"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 404:
            print("Error: GitHub user not found.")
            return

        response.raise_for_status()
        data = response.json()

        print("\nGitHub User Report")
        print("------------------")
        print("Username:", data.get("login", "N/A"))
        print("Name:", data.get("name", "N/A"))
        print("Company:", data.get("company", "N/A"))
        print("Location:", data.get("location", "N/A"))
        print("Public Repositories:", data.get("public_repos", 0))

    except requests.exceptions.Timeout:
        print("Error: Request timed out.")
    except requests.exceptions.RequestException as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
