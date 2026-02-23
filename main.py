from core.filter import filter_relevant_jobs
from database.models import init_db, save_lead
from notifier.whatsapp import send_whatsapp_message
from scraper.freelancer_scraper import fetch_freelancer_projects
from scraper.remote_ok import fetch_remote_ok_jobs
from scraper.wwr import fetch_wwr_jobs

def safe_fetch(fetch_function):
    try:
        return fetch_function()
    except Exception as e:
        print(f"Source failed: {fetch_function.__name__} → {e}")
        return []

def main():
    print("Agent starting...\n")

    init_db()

    jobs_remote_ok = safe_fetch(fetch_remote_ok_jobs)
    jobs_wwr = safe_fetch(fetch_wwr_jobs)
    jobs_freelancer = safe_fetch(fetch_freelancer_projects)
    all_jobs = jobs_remote_ok + jobs_wwr + jobs_freelancer
    relevant_jobs = filter_relevant_jobs(all_jobs)
    relevant_jobs.sort(key=lambda x: x["score"], reverse=True)
    new_leads = []

    for job in relevant_jobs:
        if save_lead(job):
            new_leads.append(job)

    print(f"New leads saved: {len(new_leads)}")

    if new_leads:
        summary = f"✅ {len(new_leads)} new opportunities found"
        send_whatsapp_message(summary)

        for job in new_leads[:3]:
            message = (
                "🔥 High Match Lead\n\n"
                f"Title: {job['title']}\n"
                f"Score: {job['score']}\n"
                f"Apply: {job['link']}"
            )
            send_whatsapp_message(message)


if __name__ == "__main__":
    main()
