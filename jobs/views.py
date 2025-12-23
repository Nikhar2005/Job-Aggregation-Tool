from django.shortcuts import render
from .scraper.weworkremotely_scraper import scrape_weworkremotely
import json
import os

def index(request):
    jobs = []

    if request.method == "POST":
        designation = request.POST.get("designation","") # Get designation from form
        location = request.POST.get("location" ,"") # Get location from form

        jobs = scrape_weworkremotely(designation, location) # Scrape jobs

        # Save JSON
        os.makedirs("output", exist_ok=True)
        with open("output/jobs.json", "w") as f:
            json.dump(jobs, f, indent=4)

    return render(request, "jobs/index.html", {"jobs": jobs}) # Render template with jobs
