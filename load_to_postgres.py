def load_books_to_postgres(data, conn):
    cursor = conn.cursor()

    create_table = """
        CREATE TABLE IF NOT EXISTS  book_data(
        product_id SERIAL PRIMARY KEY,
        Title TEXT,
        Price NUMERIC,
        Rating INTEGER,
        Stock TEXT,
        Link TEXT
        );
        TRUNCATE TABLE book_data RESTART IDENTITY;
        """
    cursor.execute(create_table)

    insert_query = """
    INSERT INTO book_data
    (Title, Price, Rating, Stock, Link)    
    VALUES (%s, %s, %s, %s, %s)
    """

    for row in data:
        cursor.execute(insert_query,(
            row['Title'],
            row['Price'],
            row['Rating'],
            row['Stock'],
            row['Link']
        ))
    conn.commit()
    conn.close()