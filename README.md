# news_scraper
Project Title: News Headlines Web Scraper

Objective:
Automate the extraction of top news headlines from a public news website and save them to a text file.

Tools Used:
- Python
- requests
- BeautifulSoup (bs4)

How It Works:
1. Sends an HTTP request to a news website (default: BBC News).
2. Parses the HTML response using BeautifulSoup.
3. Extracts text from all <h2> tags (common tag used for headlines).
4. Saves the headlines to a local text file named "headlines.txt".

File Structure:
- news_scraper.py       --> Main Python script to run the scraper
- headlines.txt         --> Output file containing the extracted headlines

Instructions to Run:
1. Make sure Python is installed on your system.
2. Install required libraries (if not already installed):
   pip install requests beautifulsoup4
3. Run the script:
   python news_scraper.py
4. After execution, check the file "headlines.txt" for the list of headlines.

Notes:
- You can change the `URL` in the script to scrape headlines from a different news website.
- Ensure that scraping complies with the terms of service of the target website.
- Some websites load headlines using JavaScript; this script won't work on those unless enhanced with tools like Selenium.

Outcome:
Automated collection and storage of current top news headlines for offline use or further processing.
