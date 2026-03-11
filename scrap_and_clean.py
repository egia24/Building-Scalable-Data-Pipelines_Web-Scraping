from bs4 import BeautifulSoup
import requests
import pandas as pd

def clean_and_scrap(page):
    books_data = []

    rating_map = {
        'One' : 1,
        'Two' : 2,
        'Three' : 3,
        'Four' : 4,
        'Five' : 5
    }

    for page_number in range(page+1):
        url=f'https://books.toscrape.com/catalogue/page-{page_number}.html'

        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        product_pod = soup.find_all("article", class_ ="product_pod")
        for i in product_pod :
            # Get the raw data
            title = i.find("h3").a["title"]
            book_link = i.find("h3").a["href"]
            price = i.find("p", class_='price_color').text
            stock = i.find("p", class_='instock availability').text.strip()
            rating = i.find("p")['class'][1]

            #Cleaning raw data
            price = price.replace('Â£', '')
            rating = rating_map.get(rating, None)
            book_link = f'https://books.toscrape.com/{book_link}'

            #Append to book_data list
            books_data.append(
                {
                    'Title' : title,
                    'Stock' : stock,
                    'Price' : price,
                    'Rating' : rating,
                    'Link' : book_link
                }
        )
    return books_data

clean_and_scrap(2)