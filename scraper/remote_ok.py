import requests

REMOTE_OK_API = "https://remoteok.com/api"

def fetch_remote_ok_jobs():
    response = requests.get(REMOTE_OK_API, timeout=15)
    response.raise_for_status()

    data = response.json()

    jobs = []

    for job in data[1:]:
        title = job.get("position", "")
        description = job.get("description", "")
        link = job.get("url", "")

        if not title:
            continue

        jobs.append({
            "title": title,
            "link": link,
            "description": description
        })

    return jobs