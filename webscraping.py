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

url='https://www.scrapethissite.com/pages/forms/'
content = fetch_web_content(url)
if content:
    print(content[:])  # Print the first 1000 characters of the response  

soup = BeautifulSoup(content, 'html.parser')
# Find table rows, extract team names, wins, losses, etc.

####""""rows = soup.find_all('tr')
#for row in rows:
 #   columns = row.find_all('td')
  #  if columns:
   ##    wins = columns[1].text.strip()
     #   losses = columns[2].text.strip()
      #  print(f"Team: {team_name}, Wins: {wins}, Losses: {losses}")"""####