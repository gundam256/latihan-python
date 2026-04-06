import requests
from api_helper import get_github_status # Mengambil fungsi dari file lain

def run_app():
    print("--- Zaky's Python System ---")
    status_code = get_github_status()
    print(f"Mengecek API GitHub... Status: {status_code}") [cite: 79]

if __name__ == "__main__":
    run_app()
