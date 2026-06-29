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
	text_ui = TextUI(text_manager, utility)
	menu = Menu(text_ui)
	
	while True:
		active_account = bank_system.main()
		print(active_account)
		if active_account:
			print(f"Welcome {active_account.user_id} To Text Masseging App")
			menu.main_menu(active_account)
			bank_repo.update_active_account(active_account.user_id, active_account.password)	
		
main()
