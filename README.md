# Job Aggregation Tool (Django + BeautifulSoup)

## 📌 Project Overview

The **Job Aggregation Tool** is a Django-based web application that scrapes job listings from online job portals and displays them in a user-friendly web interface. Users can search for jobs using optional filters such as **Designation**, **Location**, and **Experience Level**.

The project uses **Python**, **BeautifulSoup**, and **Django** to collect, filter, and present job data. Scraped job listings are also stored in **JSON format** for further use.

---

## 🎯 Objectives

- Scrape job listings from job portals (currently **WeWorkRemotely**)
- Allow users to search jobs using filters
- Display results in a web-based UI
- Store aggregated job data in JSON format

---

## 🛠 Technology Stack

- **Programming Language:** Python
- **Web Framework:** Django
- **Web Scraping:** BeautifulSoup, Requests
- **Frontend:** HTML (Django Templates)
- **Data Storage:** JSON

---

## 🌐 Job Portals Used

- **WeWorkRemotely** – [https://weworkremotely.com](https://weworkremotely.com)

> Note: WeWorkRemotely does not provide structured APIs for experience or salary. These fields are handled as optional or marked as "Not Mentioned".

---

## 📂 Project Structure

```
job_scraper_ui/
│
├── job_scraper_ui/
│   ├── settings.py
│   ├── urls.py
│
├── jobs/
│   ├── views.py
│   ├── urls.py
│   ├── scraper/
│   │   └── weworkremotely_scraper.py
│   ├── templates/
│   │   └── jobs/
│   │       └── index.html
|   ├── static/
|       └── css/
|           └── style.css
│
├── output/
│   └── jobs.json
│
├── requirements.txt
├── manage.py
└── README.md
```

---

## ⚙️ Features

- Search filters (Designation, Location)
- Dynamic job scraping using BeautifulSoup
- Django-based UI
- JSON export of job data
- Graceful handling of empty inputs (shows all jobs)

---

## ▶️ How to Run the Project

### 1️⃣ Install Dependencies

```bash
pip install django requests beautifulsoup4
```

### 2️⃣ Run Django Server

```bash
python manage.py runserver
```

### 3️⃣ Open Browser

```
http://127.0.0.1:8000/
```

---

## 🧪 Sample Input

- **Designation:** Engineer
- **Location:** Remote

_(Fields can be left blank to view all jobs)_

---

## 📄 Sample Output (JSON)

```json
{
  "job_title": "Senior Growth Designer (Remote)",
  "company_name": "Hospitable",
  "location": "Remote, Oregon, United States",
  "experience_required": "Not Mentioned",
  "salary": "Not Mentioned",
  "job_portal": "WeWorkRemotely",
  "job_url": "https://weworkremotely.com/remote-jobs/hospitable-senior-growth-designer-remote"
}
```

---

## ⚠️ Challenges Faced

- No official search or filter API on WeWorkRemotely
- Experience information not consistently available
- Location is often generic due to remote-first jobs

---

## 🚀 Future Enhancements

- Add more job portals (Indeed, Naukri using Selenium)
- Improve UI using Bootstrap
- Add download buttons for JSON/Excel
- Build REST API using Django REST Framework

---

## 👨‍💻 Author

**Nikhar Dodiya**

Computer Engineering Student | Python & Django Developer
