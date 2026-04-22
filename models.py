class Task:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.status = "Pending"

    def mark_done(self):
        self.status = "Done"

    def __str__(self):
        return f"[{self.id} {self.name} - {self.status}]"
        
