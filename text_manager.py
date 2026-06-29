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
	
	def delete_message(self, Id, Sender):
		return self.text_repo.delete_message(Id, Sender)
