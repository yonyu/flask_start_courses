```script

mkdir froshims



cd froshims



mkdir templates



python -m venv .venv

.venv\\Scripts\\activate
deactivate

pip install flask

flask run


pip3 install cs50


-- create a db or open it
sqlite3 froshims.db

.schema

create table registrants (id INTEGER, name TEXT NOT NULL, sport TEXT NOT NULL, PRIMARY KEY(id));

select * from registrants;
.quit


```

