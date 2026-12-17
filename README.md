# Crime Record Database

## Setup

1. Install Python and MySQL. Install the Python connector:

   ```powershell
   python -m pip install mysql-connector-python
   ```

2. Run `CrimeRecordDataBase.sql` in MySQL to create the database and tables.
3. Set the database password in the terminal where you will run the app, then start it:

   ```powershell
   $env:CRIME_DB_PASSWORD = "your_mysql_password"
   python crime_gui.py
   ```

The app connects to MySQL on `localhost` as `root` and reads its password from
`CRIME_DB_PASSWORD`. For anything beyond local development, use a dedicated
MySQL account with only the permissions the app needs.

Do not commit passwords, `.env` files, or real personal/criminal-record data.
