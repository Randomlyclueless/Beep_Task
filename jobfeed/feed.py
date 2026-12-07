"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re


CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = (city or "").strip().lower()
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    if not experience:
        return None

    e = experience.lower()

    if "fresher" in e or "intern" in e:
        return 0

    nums = re.findall(r"\d+", e)

    return min(map(int, nums)) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience", ""))
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove duplicate posts using company, title and city (case-insensitive)."""
    seen, out = set(), []

    for j in jobs:
        k = (
            j.get("company", "").strip().lower(),
            j.get("title", "").strip().lower(),
            j.get("city", "").strip().lower(),
        )

        if k not in seen:
            seen.add(k)
            out.append(j)

    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """
    Search jobs by city and role.

    By default, return only fresher-friendly jobs.
    Results are sorted by newest posting date first.
    """
    results = dedupe(jobs)

    if fresher_only:
        results = [job for job in results if is_fresher(job)]

    if city and city.strip():
        requested_city = normalize_city(city)
        results = [
            job for job in results
            if normalize_city(job.get("city", "")) == requested_city
        ]

    if role_contains and role_contains.strip():
        keyword = role_contains.strip().lower()
        results = [
            job for job in results
            if keyword in job.get("title", "").lower()
        ]

    results = sorted(results, key=lambda job: job.get("posted_on", ""), reverse=True)

    return [dict(job, city=normalize_city(job.get("city", ""))) for job in results]