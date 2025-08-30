# Political Candidate Social Media Scraper

## 📝 Overview

This project contains a set of Python scripts designed to scrape social media handles of U.S. congressional candidates from the 2016, 2018, 2020, and 2022 election cycles. The scraper navigates a political information website, extracts candidate data by state, and then visits each candidate's page to find their Twitter (now X) profile URL.

The final output is a CSV file for each election year, containing the candidate's name, their profile URL on the source website, and their Twitter handle.

***Disclaimer:*** *This tool was developed for educational and research purposes. Please be mindful of the terms of service of the website you are scraping and use the collected data responsibly.*

---

## ✨ Features

-   **Multi-Year Support:** Includes separate scripts for the 2016, 2018, 2020, and 2022 election cycles.
-   **State-by-State Scraping:** Iterates through a list of U.S. states to gather a comprehensive list of candidates.
-   **Candidate Page Crawling:** Follows links to individual candidate pages to find social media details.
-   **Robust Data Extraction:** Uses BeautifulSoup to parse HTML and handle variations in page structure.
-   **CSV Export:** Saves the final data neatly into a CSV file for easy use in analysis.

---

## 🚀 Getting Started

### Prerequisites

Make sure you have Python 3 installed on your system. You will also need the libraries listed in the `requirements.txt` file.

### Installation

1.  **Clone the repository:**
    ```sh
    git clone [https://github.com/KarakayaBinghamton/political-candidate-scraper.git](https://github.com/KarakayaBinghamton/political-candidate-scraper.git)
    cd political-candidate-scraper
    ```

2.  **Install the required packages:**
    ```sh
    pip install -r requirements.txt
    ```

---

## Usage

To run the scraper for a specific year, simply execute the corresponding Python script from your terminal:

```sh
# For the 2016 election data
python scrape_2016.py

# For the 2018 election data
python scrape_2018.py

# For the 2020 election data
python scrape_2020.py

# For the 2022 election data
python scrape_2022.py


.
├── scrape_2016.py        # Scraper for 2016 election candidates
├── scrape_2018.py        # Scraper for 2018 election candidates
├── scrape_2020.py        # Scraper for 2020 election candidates
├── scrape_2022.py        # Scraper for 2022 election candidates
├── requirements.txt      # List of Python dependencies
└── README.md             # This file