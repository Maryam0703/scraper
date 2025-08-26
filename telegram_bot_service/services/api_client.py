import requests
from telegram_bot_service.config import API_BASE_URL


def fetch_jobs(query: str, page: int = 1):
    url = f"{API_BASE_URL}/jobs/"
    r = requests.get(url, params={"search": query, "page": page})
    r.raise_for_status()
    return r.json()

def fetch_job_detail(job_id: int):
    url = f"{API_BASE_URL}/jobs/{job_id}/"
    r = requests.get(url)
    r.raise_for_status()
    return r.json()


