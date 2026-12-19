class MinStack:

    def __init__(self):
        self.array = []
        self.min_array = []

    def push(self, val: int) -> None:
        self.array.append(val)
        
        if self.min_array == []:
            self.min_array.append(val)
        else:
            self.min_array.append(min(self.min_array[-1], val))


    def pop(self) -> None:
        self.array.pop(-1)
        self.min_array.pop(-1)

    def top(self) -> int:
        return self.array[-1]

        
    def getMin(self) -> int:
       return self.min_array[-1]
        
