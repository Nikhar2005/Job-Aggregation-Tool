import requests
from bs4 import BeautifulSoup

BASE_URL = "https://weworkremotely.com"


def scrape_weworkremotely(designation, location):
    url = f"{BASE_URL}" # URL for WeWorkRemotely job listings
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}) # Fetch page content
    soup = BeautifulSoup(response.text, "html.parser") # Parse HTML content

    jobs = []

    listings = soup.find_all("a", class_="listing-link--unlocked") # Find all job listings

    for job in listings:
        try:
            title = job.find("h3", class_="new-listing__header__title").text.strip()

            company = job.find("p", class_="new-listing__company-name").text.strip()

            job_location = job.find(
                "p", class_="new-listing__company-headquarters"
            ).text.strip()

            sal_categories = job.find_all("p", class_="new-listing__categories__category")
            salary = "Not Mentioned"
            for item in sal_categories:
                text = item.get_text(strip=True)
                if "USD" in text or "$" in text:
                    salary = text
                    break

            job_url = BASE_URL + job.get("href")

            if location.lower() not in job_location.lower() or designation.lower() not in title.lower():
                continue

            # Append job details to the list
            jobs.append({
                "job_title": title,
                "company_name": company,
                "location": job_location,
                "experience_required": "Not Mentioned",
                "salary": salary,
                "job_portal": "WeWorkRemotely",
                "job_url": job_url
            })

        except Exception:
            continue

    return jobs
