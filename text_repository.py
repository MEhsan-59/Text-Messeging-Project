#text_repository.py
import sqlite3
from datetime import datetime

class TextRepository:
	def __init__(self):
		self.create_table()
	
	def create_table(self):
		with sqlite3.connect("Text.db") as conn:
			cursor = conn.cursor()
			cursor.execute("""CREATE TABLE IF NOT EXISTS Message(
				ID INTEGER PRIMARY KEY AUTOINCREMENT,
				Sender TEXT NOT NULL,
				Receiver TEXT NOT NULL,
				Message TEXT NOT NULL,
				DT TEXT NOT NULL,
				status INTEGER DEFAULT 0
			)""")
		
	def save_message(self, Sender, Receiver, Message):
		with sqlite3.connect("Text.db") as conn:
			cursor = conn.cursor()
			cursor.execute("INSERT INTO Message(Sender, Receiver, Message, DT) VALUES (?,?,?,?)", (Sender, Receiver, Message, datetime.now().strftime("%d.%m.%Y %H:%M")))

	def load_messages(self, Sender, Receiver):
		with sqlite3.connect("Text.db") as conn:
			cursor = conn.cursor()
			cursor.execute("SELECT * FROM Message WHERE (Sender=? OR Receiver=?) OR (Receiver=? OR Sender=?)", (Sender, Receiver, Sender, Receiver))
			rows = cursor.fetchall()
			return rows

	def delete_message(self,  Id, user_id):
		with sqlite3.connect("Text.db") as conn:
			cursor = conn.cursor()
			cursor.execute("DELETE FROM Message WHERE Sender=? AND Id=?", (user_id, Id))
	
	def unread_message(self, user_id):
		with sqlite3.connect("Text.db") as conn:
			cursor = conn.cursor()
			cursor.execute("SELECT Receiver, COUNT(*) FROM Message WHERE Status=0")
			rows = cursor.fetchall()
			return rows

	def mark_as_read(self, user_id, Receiver):
		with sqlite3.connect("Text.db") as conn:
			cursor = conn.cursor()
			cursor.execute("UPDATE Message SET Status=1 WHERE Sender=? AND Receiver=?", (user_id, Receiver))



