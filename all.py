#text_main.py
from text_repository import TextRepository
from text_manager import TextManager
from utility import Utility
from text_menu import Menu
from text_ui import TextUI
import bank_system

def main():
	bank_repo = bank_system.AccountRepository()
	bank_manager = bank_system.AccountManager(bank_repo)
	bank_ui = bank_system.AccountUI(bank_manager)
	
	text_repo = TextRepository()
	utility = Utility(text_repo)
	text_manager = TextManager(bank_repo, text_repo)
	text_ui = TextUI(text_manager, utility, bank_repo)
	menu = Menu(text_ui)
	
	while True:
		active_account = bank_system.main()
		print(active_account)
		if active_account:
			print(f"Welcome {active_account.user_id} To Text Masseging App")
			menu.main_menu(active_account)
			bank_repo.update_active_account(active_account.user_id, active_account.password)
			
		
main()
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
				DT TEXT NOT NULL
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

#text_menu.py
class Menu:
	def __init__(self, text_ui):
		self.text_ui = text_ui
		
	def main_menu(self, active_account):
		while True:				
			print("1. Send Message.")
			print("2. Log out.")
			
			choice = input("Enter your choice :")
			
			if choice == '1':
				self.text_ui.send_message(active_account.user_id)
			elif choice == '2':
				return None
			else:
				print("Invalid choice try gain.")
#text_ui.py
class TextUI:
    def __init__(self, text_manager, utility):
        self.text_manager = text_manager
        self.utility = utility

    def send_message(self, user_id):
        receiver = input("Enter receiver name: ").strip().lower()

        status, msg = self.text_manager.validate_receiver(receiver)
        if not status:
            print(msg)
            return

        while True:
            self.utility.view_message(user_id, receiver)
            message = input("Enter message (type exit): ").strip()

            if message == "exit":
                break
            status, msg = self.text_manager.send_message(
                user_id,
                receiver,
                message
            )
            print(msg)		

#text_manager.py
class TextManager:
	def __init__(self, bank_repo, text_repo):
		self.bank_repo = bank_repo
		self.text_repo = text_repo
	
	def validate_receiver(self, receiver):
		if not self.bank_repo.check_account(receiver):
			return False, "Receiver not found"
		return True, ""

	def send_message(self, sender, receiver, message):
		if not self.bank_repo.check_account(receiver):
			return False, "Receiver not found"
		
		self.text_repo.save_message(sender, receiver, message)
		return True, "Message Sent successfully"
		


#utility.py
from model import Model

class Utility:
    def __init__(self, text_repo):
        self.text_repo = text_repo
    
    def view_message(self, Sender, Receiver):
        rows = self.text_repo.load_messages(Sender, Receiver)
        print(rows)
        for r in rows:
            row = Model(*r)
            print(f"{row.Id}. {row.Sender} -- {row.Message} ON {row.Dt}")
#model.py
class Model:
    def __init__(self, Id, Sender, Receiver, Message, Dt):
        self.Id = Id
        self.Sender = Sender
        self.Receiver = Receiver
        self.Message = Message
        self.Dt = Dt
