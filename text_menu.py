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
	
               