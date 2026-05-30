# Web Scraping Project

## Overview
This project demonstrates web scraping using Python and BeautifulSoup. The scraper extracts book information from a public website and stores the collected data in a structured dataset for further analysis.

## Objective
- Use Python libraries to extract data from websites.
- Handle HTML structure and webpage navigation.
- Collect relevant information from public webpages.
- Create a custom dataset for analysis.

## Technologies Used
- Python
- Requests
- BeautifulSoup4
- Pandas

## Dataset Collected
The scraper extracts:
- Book Title
- Price
- Rating
- Availability Status

## Project Files

```plaintext
WebScrapingProject/
│
├── web_scraping_project.py
├── books_dataset.csv
└── README.md
```

## Installation

Install the required libraries:

```bash
pip install requests beautifulsoup4 pandas lxml
```

## How to Run

Execute the Python script:

```bash
python web_scraping_project.py
```

## Output

The script generates:

```plaintext
books_dataset.csv
```

Sample Data:

| Title | Price | Rating | Availability |
|--------|--------|---------|--------------|
| A Light in the Attic | £51.77 | Three | In stock |
| Tipping the Velvet | £53.74 | One | In stock |

## Features
- Extracts data from a public website.
- Navigates through multiple pages automatically.
- Parses HTML content using BeautifulSoup.
- Creates a structured dataset in CSV format.
- Suitable for data analysis and visualization.

## Skills Demonstrated
- Web Scraping
- HTML Parsing
- Data Collection
- Data Cleaning
- Dataset Creation
- Python Programming

## Conclusion

This project successfully demonstrates the use of Python web scraping techniques to collect, organize, and store data from public webpages. The generated dataset can be used for further analysis, visualization, or machine learning applications.