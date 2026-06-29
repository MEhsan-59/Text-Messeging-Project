#model.py
class Model:
    def __init__(self, Id, Sender, Receiver, Message, Dt, Status):
        self.Id = Id
        self.Sender = Sender
        self.Receiver = Receiver
        self.Message = Message
        self.Dt = Dt
        self.Status = Status
    