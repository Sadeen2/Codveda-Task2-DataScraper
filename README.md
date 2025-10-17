# Data Scraper Task2

## Overview
This project is a **Python-based Data Scraper** that extracts information about books from the website [Books to Scrape](https://books.toscrape.com/).  
It collects the following details:
- Title
- Price
- Rating
- Link to the book page  

The data is saved into a **CSV file** for easy analysis.

## Features
- Scrapes book details from a single page.
- Handles UTF-8 encoding issues.
- Outputs data to `books.csv`.
- Uses **Requests**, **BeautifulSoup**, and **Pandas**.

## Technologies Used
- Python 3.x
- Requests
- BeautifulSoup4
- Pandas

## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/Sadeen2/data-scraper.git
   
2. Navigate to the project folder:
   ```bash
   cd data-scraper
   
3. Install required packages:
   ```bash
   pip install requests beautifulsoup4 pandas
   
4. Run the scraper:
   ```bash
   python scraper.py

## Example Output

```
Title,Price,Rating,Link
A Light in the Attic,£51.77,Three,https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html
Tipping the Velvet,£53.74,One,https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html
```
## 👩‍💻 Author
**Sadeen Ryahi**  
Data Lover & Python Development Intern @ Codveda Technologies


