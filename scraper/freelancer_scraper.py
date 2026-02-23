import requests

FREELANCER_API = "https://www.freelancer.com/api/projects/0.1/projects/active/"

def fetch_freelancer_projects():
    params = {
        "query": "android",
        "limit": 20
    }

    response = requests.get(FREELANCER_API, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()

    projects = []

    for item in data.get("result", {}).get("projects", []):
        title = item.get("title", "")
        description = item.get("preview_description", "")
        link = f"https://www.freelancer.com/projects/{item.get('seo_url', '')}"

        projects.append({
            "title": title,
            "link": link,
            "description": description
        })

    return projects
