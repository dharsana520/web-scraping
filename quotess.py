import requests
from bs4 import BeautifulSoup
import csv

# Target URL
url = "https://quotes.toscrape.com/"

# Send a GET request
response = requests.get(url)

# Check response status
if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')

    # Prepare list for storing scraped data
    quotes_data = []

    # Find all quote blocks
    quotes = soup.find_all('div', class_='quote')

    for quote in quotes:
        text = quote.find('span', class_='text').get_text(strip=True)
        author = quote.find('small', class_='author').get_text(strip=True)
        tags = [tag.get_text(strip=True) for tag in quote.find_all('a', class_='tag')]
        quotes_data.append([text, author, ", ".join(tags)])

    # Write data to CSV
    with open('quotes.csv', mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["Quote", "Author", "Tags"])
        writer.writerows(quotes_data)

    print(f" {len(quotes_data)} quotes saved to 'quotes.csv'")
else:
    print(" Failed to retrieve page. Status code:", response.status_code)
