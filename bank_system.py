class Model:
	def __init__(self, id, user_id, password, created_at):
		self.id = id
		self.user_id = user_id
		self.password = password
		self.created_at = created_at

class AccountUI:
	def __init__(self, manager):
		self.manager = manager
	
	def create_account(self):
		while True:
			id = input("Enter your id (b to back) :").lower()
			if id.lower() == 'b':
				break
			password = input("Enter your passwort :")
			
			if not id.strip() or not password.strip():
				print("Empty input is not allowed.")
				continue
			status, msg = self.manager.create_account(id, password)
			print(msg)
			if not status:
				continue
	
	def login_account(self):
		while True:
			id = input("Enter your id (b to back) :").lower()
			if id.lower() == 'b':
				break
			password = input("Enter your password :")
			
			if not id.strip() or not password.strip():
				print("Empty input is not allowed.")
				continue
			status, msg = self.manager.login_account(id, password)
			if not status:
				print(msg)
				continue
			print("Account successfuly loged in")
			return msg
	
	def insert_active_account(self, user_id, password):
		return self.manager.insert_active_account(user_id, password)
	
class AccountManager:
	def __init__(self, repo):
		self.repo = repo
		
	def create_account(self, user_id, password):
		verify = self.repo.check_account(user_id, password)
		if verify:
			return False, "Account already exists"
		else:
			self.repo.save_account(user_id, password)
			return True, "Account created susccessfuly created"
	
	def login_account(self, user_id, password):
		verify = self.repo.check_account(user_id, password)
		if not verify:
			return False, "Account not exists."
		self.insert_active_account(user_id, password)
		return True, verify

	def insert_active_account(self, user_id, password):
		return self.repo.insert_active_account(user_id, password)

import sqlite3
from datetime import datetime


class AccountRepository:
	def __init__(self):
		self.create_table()
		self.create_table_active()
		
	def create_table(self):
		with sqlite3.connect("Bank.db") as conn:
			cursor = conn.cursor()
			cursor.execute("PRAGMA KEYS=ON")
			cursor.execute("""CREATE TABLE IF NOT EXISTS Bank(
				Id INTEGER PRIMARY KEY AUTOINCREMENT,
				User_id TEXT,
				Password TEXT,
				Created_at TEXT
			)""")
			
	def create_table_active(self):
		with sqlite3.connect("Bank.db") as conn:
			cursor = conn.cursor()
			cursor.execute("""CREATE TABLE IF NOT EXISTS Active_account(
				Active_id TEXT,
				Active_password TEXT
			)""")
	
	def save_account(self, user_id, password):
		with sqlite3.connect("Bank.db") as conn:
			cursor = conn.cursor()
			cursor.execute("INSERT INTO Bank (User_id, Password, Created_at) VALUES (?,?,?)", (user_id, password, datetime.now().strftime("%d.%m.%Y %H:%M:%S")))
	
	def insert_active_account(self, user_id, password):
		with sqlite3.connect("Bank.db") as conn:
			cursor = conn.cursor()
			cursor.execute("INSERT INTO Active_account (Active_id, Active_password) VALUES (?,?)", (user_id, password))
			
	def update_active_account(self, user_id, password):
		with sqlite3.connect("Bank.db") as conn:
			cursor = conn.cursor()
			rows = self.load_active_account()
			cursor.execute("DROP TABLE IF EXISTS Active_account")
			
	def load_active_account(self):
		with sqlite3.connect("Bank.db") as conn:
			cursor = conn.cursor()
			cursor.execute("SELECT * FROM Active_account")
			row = cursor.fetchall()
			if row:
				if row[0][0]:
					return self.check_account(row[0][0], row[0][1])
				else:
					return None
			return None
			
	
	def check_account(self, user_id, password=None):
		with sqlite3.connect("Bank.db") as conn:
			cursor = conn.cursor()
			if not password:
				cursor.execute("SELECT * FROM Bank WHERE User_id=?", (user_id, ))
			else:
				cursor.execute("SELECT * FROM Bank WHERE User_id=? AND Password=?", (user_id, password))
			raw_row = cursor.fetchall()
			if raw_row:
				raw_row = raw_row[0]
				clear_row = Model(*raw_row)
				return clear_row
	

def main():
	account_repo = AccountRepository()
	account_manager = AccountManager(account_repo)
	account_ui = AccountUI(account_manager)
	active_account = account_repo.load_active_account()
	if not active_account:	
		while True:
			print("\n\nWELCOME TO BANK APP")
			print("1. Create Account")
			print("2. Login Account")
			print("E. Exit.")
			
			choice = input("Enter your choice :")
			
			if choice == '1':
				account_ui.create_account()
			elif choice == '2':
				active_account = account_ui.login_account()
				return main()
			elif choice.lower() == 'e':
				exit()
			else:
				print("Invalid coice try again")
	else:
		print(f"Welcome {active_account.user_id}")
		return active_account

if __name__ == '__main__':
	main()
