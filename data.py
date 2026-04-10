import json
import re
import mysql.connector


with open('task1_d.json', 'r', encoding='utf-8') as f:
    raw_data = f.read()

fixed_data = re.sub(r':(\w+)=>', r'"\1":', raw_data)

data = json.loads(fixed_data)


conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="task1_db"
)
cursor = conn.cursor()


query = """
INSERT INTO books_data (id, title, author, genre, publisher, publication_year, price_string)
VALUES (%s, %s, %s, %s, %s, %s, %s)
"""

for item in data:
    cursor.execute(query, (
        item['id'], item['title'], item['author'], 
        item['genre'], item['publisher'], item['year'], item['price']
    ))

conn.commit()
print(f"Ingested {len(data)} rows.")
cursor.close()
conn.close()