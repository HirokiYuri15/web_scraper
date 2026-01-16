import sys
try:
    from bs4 import BeautifulSoup
    import requests
    from urllib.parse import urljoin  
    
except ImportError as I:
    print(I)
except Exception as E:
    print(E)

urls = [
    "https://books.toscrape.com",
    "https://quotes.toscrape.com",
    "https://quotes.toscrape.com/scroll",
    "https://quotes.toscrape.com/js/",
    "https://www.scrapethissite.com/pages/simple/",
    "https://www.scrapethissite.com/pages/forms/",
    "https://www.scrapethissite.com/pages/frames/",
    "https://webscraper.io/test-sites/e-commerce/allinone",
    "https://the-internet.herokuapp.com/",
    "https://en.wikipedia.org/wiki/List_of_highest-grossing_films",
    "https://en.wikipedia.org/wiki/Web_scraping",
    "https://news.ycombinator.com/",
    "https://www.imdb.com/chart/top/",
    "https://finance.yahoo.com/most-active",
    "https://old.reddit.com/r/python",
    "https://www.data.gov/",
    "https://pypi.org/search/?q=requests",
    "https://www.gov.uk/search/news-and-communications"
]

def headings_scraper(urls: list) -> list:
    # Headers to mimic a real browser
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        htmls = list(map(lambda url: requests.get(url=url, headers=headers), urls))
        # Check for successful responses
        for i, response in enumerate(htmls):
            if response.status_code != 200:
                print(f"Warning: URL {urls[i]} returned status code {response.status_code}")
        
        soups = list(map(lambda html: BeautifulSoup(html.text, "lxml"), htmls))
        heading_tags = list(map(lambda soup: soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"]), soups))
        headings_text = list(map(lambda lst: list(map(lambda tag: tag.get_text().strip(), lst)), heading_tags))
        return headings_text
    
    except Exception as E:
        print(f"Error scraping: {E}")
        return []


headings = headings_scraper(urls=urls)

for website_headings in headings:
    for individual_heading in website_headings:
        print(individual_heading)