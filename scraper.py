import requests
from bs4 import BeautifulSoup
import os


def scrape_page(url):

    response = requests.get(
        url,
        timeout=20,
        headers={
            "User-Agent": "Mozilla/5.0"
        }
    )

    response.raise_for_status()

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    for tag in soup([
        "script",
        "style",
        "nav",
        "footer",
        "header"
    ]):
        tag.decompose()

    text = soup.get_text(
        separator=" ",
        strip=True
    )

    return text


# Trusted educational sources
urls = [
    "https://en.wikibooks.org/wiki/Python_Programming",
    "https://en.wikibooks.org/wiki/Python_Programming/Overview",
    "https://en.wikibooks.org/wiki/Data_Structures"
]


os.makedirs(
    "data/raw",
    exist_ok=True
)


all_content = ""


for url in urls:

    print(f"Scraping: {url}")

    try:

        text = scrape_page(url)

        all_content += "\n\n"
        all_content += f"SOURCE: {url}\n"
        all_content += text

        print("Success!")

    except Exception as e:

        print(f"Failed: {e}")


with open(
    "data/raw/content.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write(all_content)


print("\nData collection completed!")
print("Saved to: data/raw/content.txt")