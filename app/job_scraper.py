import requests
from bs4 import BeautifulSoup

def search_jobs(keyword):

    jobs = []

    url = f"https://remoteok.com/remote-{keyword}-jobs"

    headers = {
        "User-Agent":"Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.text, "html.parser")

    listings = soup.find_all("tr", class_="job")

    for job in listings:

        title = job.get("data-position")
        company = job.get("data-company")

        jobs.append({
            "title": title,
            "company": company
        })

    return jobs