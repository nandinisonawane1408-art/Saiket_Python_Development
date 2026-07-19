import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

try:
    response = requests.get(url)

    if response.status_code == 200:
        soup = BeautifulSoup(response.text, "html.parser")

        quotes = soup.find_all("span", class_="text")

        print("\n===== Quotes =====\n")

        for i, quote in enumerate(quotes, start=1):
            print(f"{i}. {quote.text}")

    else:
        print("Failed to retrieve webpage.")

except Exception as e:
    print("Error:", e)