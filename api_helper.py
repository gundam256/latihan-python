import requests

def get_github_status():
    try:
        response = requests.get('https://api.github.com') [cite: 79]
        return response.status_code [cite: 79]
    except Exception as e:
        return f"Error: {e}"
