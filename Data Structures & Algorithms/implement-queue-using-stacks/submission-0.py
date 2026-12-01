class MyQueue:

    def __init__(self):
        self.arr1=[]
        

    def push(self, x: int) -> None:
        self.arr1.append(x)

    def pop(self) -> int:
        return self.arr1.pop(0)

    def peek(self) -> int:
        return self.arr1[0]
        

    def empty(self) -> bool:
        return False if self.arr1 else True

        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()