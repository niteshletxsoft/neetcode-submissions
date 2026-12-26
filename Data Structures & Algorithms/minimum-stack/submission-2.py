class MinStack:

    def __init__(self):
        self.data = []
        self.min = []

    def push(self, val: int) -> None:
        if not self.min:
            self.min.append(val)
        elif self.min[-1] > val:
            self.min.append(val)
        self.data.append(val)

    def pop(self) -> None:
        n = self.data.pop()
        if self.min[-1] == n and n not in self.data:
            self.min.pop()

    def top(self) -> int:
        return self.data[-1] if self.data else 0

    def getMin(self) -> int:
        return self.min[-1] if self.min else 0