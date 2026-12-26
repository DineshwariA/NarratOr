import os

import mysql.connector

connection = None


def save(title, seconds):
    """Add one activity row. The app keeps working if MySQL is unavailable."""
    global connection
    try:
        if connection is None:
            connection = mysql.connector.connect(
                host="localhost", user="root", connection_timeout=2,
                password=os.environ.get("NARRATOR_DB_PASSWORD", ""), autocommit=True)
            cursor = connection.cursor()
            cursor.execute("CREATE DATABASE IF NOT EXISTS narrator")
            cursor.execute("USE narrator")
            cursor.execute("""CREATE TABLE IF NOT EXISTS activity (
                id INT AUTO_INCREMENT PRIMARY KEY,
                logged_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                title VARCHAR(500),
                seconds INT)""")
        connection.cursor().execute(
            "INSERT INTO activity (title, seconds) VALUES (%s, %s)", (title[:500], seconds))
    except mysql.connector.Error as error:
        print("MySQL:", error)
        connection = None
