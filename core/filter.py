from core.profile import PROFILE

def score_job(job):
    text = (job["title"] + " " + job["description"]).lower()

    score = 0

    for word in PROFILE["primary_keywords"]:
        if word in text:
            score += 3

    for word in PROFILE["secondary_keywords"]:
        if word in text:
            score += 1

    for word in PROFILE["negative_keywords"]:
        if word in text:
            score -= 5

    return score

def filter_relevant_jobs(jobs):
    results = []

    for job in jobs:
        job["score"] = score_job(job)

        if job["score"] >= PROFILE["minimum_score"]:
            results.append(job)

    return results