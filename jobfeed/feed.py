"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re


CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip().lower()
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts."""
    e = experience.lower()

    if "fresher" in e or "intern" in e:
        return 0

    nums = re.findall(r"\d+", e)

    return min(map(int, nums)) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove duplicate posts using company, title and city."""
    seen, out = set(), []

    for j in jobs:
        k = (
            j["company"].strip().lower(),
            j["title"].strip().lower(),
            j["city"].strip().lower()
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

    # Step 1: Remove duplicate jobs
    results = dedupe(jobs)

    # Step 2: Keep only fresher-friendly jobs if requested
    if fresher_only:
        results = [
            job for job in results
            if is_fresher(job)
        ]

    # Step 3: Filter by city
    if city:
        requested_city = normalize_city(city)

        results = [
            job for job in results
            if normalize_city(job["city"]) == requested_city
        ]

    # Step 4: Filter by job title
    if role_contains:
        keyword = role_contains.strip().lower()

        results = [
            job for job in results
            if keyword in job["title"].lower()
        ]

    # Step 5: Sort newest jobs first
    results = sorted(
        results,
        key=lambda job: job["posted_on"],
        reverse=True
    )

    # Step 6: Return jobs with normalized city names
    return [
        dict(job, city=normalize_city(job["city"]))
        for job in results
    ]
