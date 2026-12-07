
from jobfeed.feed import load, search, is_fresher

def test_search_by_city():
    jobs = load()

    results = search(
        jobs,
        city="Pune"
    )

    assert all(job["city"] == "Pune" for job in results)


def test_search_by_role():
    jobs = load()

    results = search(
        jobs,
        role_contains="analyst"
    )

    assert all(
        "analyst" in job["title"].lower()
        for job in results
    )


def test_fresher_filter():
    jobs = load()
    results = search(jobs)

    assert all(is_fresher(job) for job in results)


def test_sorting_newest_first():
    jobs = load()

    results = search(jobs, fresher_only=False)

    dates = [job["posted_on"] for job in results]

    assert dates == sorted(dates, reverse=True)


def test_combined_filters():
    jobs = load()

    results = search(
        jobs,
        city="Pune",
        role_contains="analyst",
        fresher_only=True
    )

    assert all(job["city"] == "Pune" for job in results)
    assert all(
        "analyst" in job["title"].lower()
        for job in results
    )
