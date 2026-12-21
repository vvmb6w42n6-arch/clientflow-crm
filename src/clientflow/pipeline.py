"""Воронка сделки: от первого касания до заключения договора."""
STAGES = ["new", "qualified", "proposal", "negotiation", "contract", "won"]


class Deal:
    def __init__(self, client, source):
        self.client = client
        self.source = source
        self.stage = "new"

    def advance(self):
        i = STAGES.index(self.stage)
        if i < len(STAGES) - 1:
            self.stage = STAGES[i + 1]
        return self.stage
