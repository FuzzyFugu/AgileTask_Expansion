class Task:
    def __init__(self, title, description="", priority="medium", done=False):
        self.title = title
        self.description = description
        self.priority = priority  # "low", "medium", "high"
        self.done = False

    def complete():
        self.done = True