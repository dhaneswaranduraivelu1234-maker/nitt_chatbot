import os
import requests
from bs4 import BeautifulSoup

# Folder to store scraped text
DATA_FOLDER = "data"
os.makedirs(DATA_FOLDER, exist_ok=True)

# Hand-picked NITT URLs (we will expand later)
URLS = [
    "https://www.nitt.edu/",
    "https://www.nitt.edu/home/academics/",
    "https://www.nitt.edu/home/admissions/",
    "https://www.nitt.edu/home/departments/",
    "https://www.nitt.edu/home/facilities/",
    "https://www.nitt.edu/home/research/",
    "https://www.nitt.edu/home/students/",
    "https://www.nitt.edu/home/placements/",
    "https://www.nitt.edu/home/alumni/",
    "https://www.nitt.edu/home/contact/",
    "https://www.nitt.edu/home/academics/programmes/",
    "https://www.nitt.edu/home/academics/curriculum/",
    "https://www.nitt.edu/home/academics/calendar/",
    "https://www.nitt.edu/home/admissions/undergraduate/",
    "https://www.nitt.edu/home/admissions/postgraduate/",
    "https://www.nitt.edu/home/admissions/phd/",
    "https://www.nitt.edu/home/departments/cse/",
    "https://www.nitt.edu/home/departments/ece/",
    "https://www.nitt.edu/home/departments/eee/",
    "https://www.nitt.edu/home/departments/mech/",
    "https://www.nitt.edu/home/departments/civil/",
    "https://www.nitt.edu/home/departments/chem/",
    "https://www.nitt.edu/home/departments/meta/",
    "https://www.nitt.edu/home/departments/prod/",
    "https://www.nitt.edu/home/departments/ice/",
    "https://www.nitt.edu/home/departments/arch/",
    "https://www.nitt.edu/home/departments/mca/",
    "https://www.nitt.edu/home/facilities/library/",
    "https://www.nitt.edu/home/facilities/hostels/",
    "https://www.nitt.edu/home/facilities/sports/",
    "https://www.nitt.edu/home/facilities/hospital/",
    "https://www.nitt.edu/home/facilities/bank/",
    "https://www.nitt.edu/home/facilities/shopping/",
    "https://www.nitt.edu/home/students/clubs/",
    "https://www.nitt.edu/home/students/activities/",
    "https://www.nitt.edu/home/students/scholarships/",
    "https://www.nitt.edu/home/students/faq/",
    "https://www.nitt.edu/home/placements/statistics/",
    "https://www.nitt.edu/home/placements/recruiters/",
    "https://www.nitt.edu/home/research/centres/",
    "https://www.nitt.edu/home/research/projects/",
    "https://www.nitt.edu/home/research/publications/",
    "https://www.nitt.edu/home/alumni/network/",
    "https://www.nitt.edu/home/alumni/events/",
    "https://www.nitt.edu/home/news/",
    "https://www.nitt.edu/home/announcements/",
    "https://www.nitt.edu/home/tenders/",
    "https://www.nitt.edu/home/careers/",
]


def scrape_page(url, index):
    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        # Remove scripts/styles
        for tag in soup(["script", "style"]):
            tag.decompose()

        text = soup.get_text(separator="\n")
        text = "\n".join(line.strip() for line in text.splitlines() if line.strip())

        file_path = os.path.join(DATA_FOLDER, f"page_{index}.txt")

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(f"URL: {url}\n\n{text}")

        print(f"Saved: {url}")

    except Exception as e:
        print(f"Error scraping {url}: {e}")


def main():
    for i, url in enumerate(URLS):
        scrape_page(url, i)


if __name__ == "__main__":
    main()
