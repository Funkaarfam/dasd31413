
import sqlite3

conn = sqlite3.connect("database.db")
c = conn.cursor()

c.execute("DROP TABLE IF EXISTS users")
c.execute("DROP TABLE IF EXISTS settings")

c.execute("CREATE TABLE users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT, password TEXT)")
c.execute("CREATE TABLE settings (id INTEGER PRIMARY KEY AUTOINCREMENT, bg_color TEXT, heading_text TEXT)")

c.execute("INSERT INTO users (username,password) VALUES ('root','root')")
c.execute("INSERT INTO settings (bg_color,heading_text) VALUES ('#f4f4f4','Welcome to the Painting Gallery')")

conn.commit()
conn.close()

print("Database initialized")
