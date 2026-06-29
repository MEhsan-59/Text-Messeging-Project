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

    def load_unread_messages(self, user_id):
        rows = self.text_repo.unread_message(user_id)
        for row in rows:
            print(row)
            if row[0] == user_id:
                continue        
            print(f"{row[0]}. {row[1]} (Unread Messages).")
            
    def mark_as_read(self, user_id, receiver):
        return self.text_repo.mark_as_read(user_id, receiver)