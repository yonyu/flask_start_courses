# Flask APIs

The search result updates automatically when a user types in the search input.

```script
mkdir show
cd show
python -m venv .venv

.venv\Scripts\activate
python.exe -m pip install --upgrade pip
pip install Flask cs50

- verify the database

sqlite3 shows.db
.schema
select * from shows where title like '%office%';



flask run
http://127.0.0.1:5000
Enter "office " and then click the 'Search' button


http://127.0.0.1:5000/search?q=office

```

