import requests
from bs4 import BeautifulSoup

# URL of a news website (example: BBC News)
url = "https://www.bbc.com/news"

# Fetch the HTML content
response = requests.get(url)
if response.status_code != 200:
    print("Failed to retrieve the webpage")
    exit()

# Parse the page
soup = BeautifulSoup(response.text, "html.parser")

# Extract headlines (BBC often uses <h2> for headlines)
headlines = []
for h2 in soup.find_all("h2"):
    text = h2.get_text(strip=True)
    if text and text not in headlines:  # avoid duplicates
        headlines.append(text)

# Save to a .txt file
with open("headlines.txt", "w", encoding="utf-8") as f:
    for idx, headline in enumerate(headlines, 1):
        f.write(f"{idx}. {headline}\n")

print(f"Scraped {len(headlines)} headlines and saved to headlines.txt")
