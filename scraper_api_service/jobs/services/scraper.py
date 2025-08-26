from datetime import datetime
import requests


def fetch_remoteok_jobs():
    url = "https://remoteok.com/api"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return []

    data = response.json()

    jobs = []
    for job in data[1:]:
        jobs.append({
            "title": job.get("position"),
            "company": job.get("company"),
            "location": job.get("location") or "Worldwide",
            "salary": job.get("salary") or "Unknown",
            "skills": job.get("tags", []),
            "url": job.get("url"),
            "posted_at": job.get("date"),
            "scraped_at": datetime.utcnow().isoformat()
        })

    return jobs


if __name__ == "__main__":
    jobs = fetch_remoteok_jobs()




