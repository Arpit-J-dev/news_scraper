import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"
response = requests.get(URL)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    headlines = soup.find_all('h2')
    headlines_text = [h.get_text(strip=True) for h in headlines if h.get_text(strip=True)]

    with open("headlines.txt", "w", encoding="utf-8") as file:
        for i, title in enumerate(headlines_text, start=1):
            file.write(f"{i}. {title}\n")
    print("Headlines scraped and saved to 'headlines.txt' successfully.")
else:
    print(f"Failed to retrieve the page. Status code: {response.status_code}")
