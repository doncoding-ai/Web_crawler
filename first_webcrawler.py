import requests
from bs4 import BeautifulSoup
import re

# URL to crawl
url = "https://doncoding-ai.github.io/Elito/#"

# Fetch page
response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
soup = BeautifulSoup(response.text, "html.parser")

# Extract metadata
# 1. Title
title = soup.find("title").get_text(strip=True)

# 2. Owner/Author (if available in meta tags or on page)
author = soup.find("meta", attrs={"name": "author"})
author = author["content"] if author else "Not specified"

# 3. First topic (usually first <h2>)
first_topic = soup.find("h2").get_text(strip=True) if soup.find("h2") else "No topic found"

# 4. First sentence (from the first <p>)
first_paragraph = soup.find("p").get_text(strip=True) if soup.find("p") else ""
first_sentence = re.split(r'(?<=[.!?]) +', first_paragraph)[0] if first_paragraph else "No sentence found"

# Print results
print("Name (Title):", title)
print("Owner (Author):", author)
print("First Topic:", first_topic)
print("First Sentence:", first_sentence)
