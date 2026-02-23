import requests
import xml.etree.ElementTree as ET

WWR_RSS_URL = "https://weworkremotely.com/remote-jobs.rss"

def fetch_wwr_jobs():
    response = requests.get(WWR_RSS_URL)
    response.raise_for_status()

    root = ET.fromstring(response.content)

    jobs = []

    for item in root.iter(".//item"):
        title = item.findtext("title", "")
        link = item.findtext("link", "")
        description = item.findtext("description", "")

        jobs.append({
            "title": title,
            "link": link,
            "description": description
        })

    return jobs
