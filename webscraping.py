from bs4 import BeautifulSoup
import requests
url='https://www.scrapethissite.com/pages/forms/'
def fetch_web_content(url):
    try:
        response = requests.get(url)
        response.raise_for_status()  # Check for HTTP errors
        return response.text
    except requests.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return None
print("Fetching web content...")
web_content = fetch_web_content(url)
if web_content:
    soup = BeautifulSoup(web_content, 'html.parser')
    print("Web content fetched successfully.")
    # You can now use soup to parse the HTML content
#print content of the page
    print(soup.prettify())
