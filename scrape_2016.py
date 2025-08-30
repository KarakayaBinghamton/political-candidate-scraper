

import requests
from bs4 import BeautifulSoup
import pandas as pd

# List of states
states = [
    "Alabama", "Alaska", "Arizona", "Arkansas", "California", "Colorado",
    "Connecticut", "Delaware", "Florida", "Georgia", "Hawaii", "Idaho",
    "Illinois", "Indiana", "Iowa", "Kansas", "Kentucky", "Louisiana",
    "Maine", "Maryland", "Massachusetts", "Michigan", "Minnesota",
    "Mississippi", "Missouri", "Montana", "Nebraska", "Nevada",
    "New_Hampshire", "New_Jersey", "New_Mexico", "New_York",
    "North_Carolina", "North_Dakota", "Ohio", "Oklahoma", "Oregon",
    "Pennsylvania", "Rhode_Island", "South_Carolina", "South_Dakota",
    "Tennessee", "Texas", "Utah", "Vermont", "Virginia", "Washington",
    "West_Virginia", "Wisconsin", "Wyoming"
]

# Base URL for constructing candidate URLs
base_url = "Put Your Base URL Here"
# URL template
url_template = "Put Your URL Template Here"

# Step 1: Fetch the HTML content
def fetch_html(url):
    response = requests.get(url)
    if response.status_code == 200:
        print(f"Successfully fetched the page: {url}")
        return response.content
    else:
        print(f"Failed to fetch the page. Status code: {response.status_code}")
        return None

# Step 2: Parse the HTML content and find state section
def find_state_section(content, state):
    soup = BeautifulSoup(content, "html.parser")
    section = soup.find("span", id=state)
    if section:
        print(f"Found {state} section")
        return section
    else:
        print(f"{state} section not found")
        return None

# Step 3: Extract candidate data from state section
def extract_candidate_data(section, state):
    data = []
    current_office = None
    current_party = None

    # Iterate through the siblings of the state section to extract the relevant information
    for elem in section.find_all_next():
        if elem.name == "h1" and elem.find("span", id=state):
            break
        if elem.name == "h2" and "mw-headline" in elem.span.get("class", []):
            current_office = elem.get_text(strip=True)
            #print(f"Office: {current_office}")  # Debugging output
        elif elem.name == "h3" and "mw-headline" in elem.span.get("class", []):
            current_party = elem.get_text(strip=True)
            #print(f"Party: {current_party}")  # Debugging output
        elif elem.name == "div" and "mobile-columns" in elem.get("class", []):
            if current_office and current_party:
                candidates = elem.find_all("li")
                for candidate in candidates:
                    name = candidate.get_text(strip=True)
                    relative_url = candidate.find("a")["href"]
                    candidate_url = f"{base_url}{relative_url}"
                    data.append([name, current_office, current_party, candidate_url])
                    #print(f"Added candidate: {name} for {current_party} ({current_office}) - {candidate_url}")  # Debugging output

    return data

# Step 4: Fetch and extract Twitter URLs from candidate pages
def extract_twitter_urls(candidate_data):
    twitter_urls = []
   
    for name, candidate_url in candidate_data:
        html_content = fetch_html(candidate_url)
        if html_content:
            soup = BeautifulSoup(html_content, "html.parser")
            contact_sections = soup.find_all("div", class_="widget-row value-only white")
            for section in contact_sections:
                link_tag = section.find("a")
                if link_tag and 'twitter.com' in link_tag['href']:
                    twitter_url = link_tag['href']
                    twitter_urls.append([name, candidate_url, twitter_url])
                    #print(f"Found Twitter for {name}: {twitter_url}")  # Debugging output

    return twitter_urls

# Iterate through all states and collect candidate data
all_candidate_data = []

for state in states:
    state_url = url_template.format(state)
    html_content = fetch_html(state_url)
    if html_content:
        state_section = find_state_section(html_content, state)
        if state_section:
            state_candidate_data = extract_candidate_data(state_section, state)
            all_candidate_data.extend(state_candidate_data)
            
all_candidate_data = list( set( [ (cand[0], cand[3]) for cand in all_candidate_data]  ) )

# Extract Twitter URLs
twitter_data = extract_twitter_urls(all_candidate_data)

# Convert to DataFrame and save to CSV
df = pd.DataFrame(twitter_data, columns=["Name", "URL", "Twitter URL"])
df.to_csv("us_congress_candidates_twitter_2016.csv", index=False)
print("Data scraping complete. Saved to us_congress_candidates_twitter_2016.csv")