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
        return response.content
    else:
        print(f"Failed to fetch the page. Status code: {response.status_code}")
        return None

# Step 2: Parse the HTML content and find state section
def find_state_section(content, state):
    soup = BeautifulSoup(content, "html.parser")
    section = soup.find("span", id=state.replace(" ", "_"))
    if section:
        return section
    else:
        print(f"No section found for state: {state}")
        return None

# Step 3: Extract candidate data from state section
def extract_candidate_data(section, state):
    data = []
    current_office = None

    for elem in section.find_all_next():
        if elem.name == "h1" and elem.find("span", id=state.replace(" ", "_")):
            break
        if elem.name == "h2" and elem.find("span", class_="mw-headline"):
            current_office = elem.get_text(strip=True)
        elif elem.name == "ol" and "split-cols-c-list" in elem.get("class", []):
            candidates = elem.find_all("li")
            for candidate in candidates:
                name = candidate.get_text(strip=True)
                relative_url = candidate.find("a")["href"]
                # Ensure relative URL starts correctly
                if not relative_url.startswith("http"):
                    candidate_url = f"{base_url}{relative_url}"
                else:
                    candidate_url = relative_url
                data.append([name, current_office, candidate_url])
    return data

# Step 4: Fetch and extract Twitter URLs from candidate pages
def extract_twitter_urls(candidate_data):
    twitter_urls = []
    total_candidates = len(candidate_data)
   
    for idx, (name, office, candidate_url) in enumerate(candidate_data):
        print(f"Processing candidate: {name}, URL: {candidate_url}")  # Debug print
        html_content = fetch_html(candidate_url)
        if html_content:
            soup = BeautifulSoup(html_content, "html.parser")
            contact_sections = soup.find_all("div", class_="widget-row value-only white")
            for section in contact_sections:
                link_tag = section.find("a")
                if link_tag and 'twitter.com' in link_tag['href']:
                    twitter_url = link_tag['href']
                    twitter_urls.append([name, candidate_url, twitter_url])
        # Print progress
        print(f"Processing candidate {idx + 1}/{total_candidates} ({(idx + 1) / total_candidates:.2%} complete)")

    return twitter_urls

# Iterate through all states and collect candidate data
all_candidate_data = []

for idx, state in enumerate(states):
    state_url = url_template.format(state.replace(" ", "_"))
    html_content = fetch_html(state_url)
    if html_content:
        state_section = find_state_section(html_content, state)
        if state_section:
            state_candidate_data = extract_candidate_data(state_section, state)
            all_candidate_data.extend(state_candidate_data)
    # Print progress
    print(f"Processing state {idx + 1}/{len(states)} ({(idx + 1) / len(states):.2%} complete)")

# Remove duplicates and extract Twitter URLs
all_candidate_data = list(set(tuple(candidate) for candidate in all_candidate_data))
print(f"\n\n{len(all_candidate_data)} unique candidates")

# Extract Twitter URLs
twitter_data = extract_twitter_urls(all_candidate_data)

# Convert to DataFrame and save to CSV
df = pd.DataFrame(twitter_data, columns=["Name", "URL", "Twitter URL"])
df.to_csv("us_congress_candidates_twitter_2020.csv", index=False)
print("Data scraping complete. Saved to us_congress_candidates_twitter_2020.csv")