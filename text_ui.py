#text_ui.py
class TextUI:
    def __init__(self, text_manager, utility):
        self.text_manager = text_manager
        self.utility = utility

    def send_message(self, user_id):
        self.utility.load_unread_messages(user_id)
        receiver = input("Enter receiver name: ").strip().lower()

        status, msg = self.text_manager.validate_receiver(receiver)
        if not status:
            print(msg)
            return
        self.utility.mark_as_read(user_id, receiver)
        while True:
            self.utility.view_message(user_id, receiver)
            message = input("Enter message (type exit, d 1): ").strip()
            if message.startswith('d '):
                id = message.split(" ")[1]
                self.text_manager.delete_message(id, user_id)
                print(id)
                continue
            if message == "exit":
                break
            status, msg = self.text_manager.send_message(user_id,receiver,message)
            print(msg)