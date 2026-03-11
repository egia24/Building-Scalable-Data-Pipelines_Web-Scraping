from scrap_and_clean import clean_and_scrap
from load_to_postgres import load_books_to_postgres
from config_db import get_connection
import pandas as pd


data = clean_and_scrap(5)
conn = get_connection()

load_books_to_postgres(data, conn)
