#stack: LIFO last in first out 
#queue: FIFO firt in first out 
# 5, 4, 3, 2, 1, 
# stack: (top) 1, 2, 3, 4, 5
# queue: (top) 5, 4, 3, 2, 1
# moving a stack onto another stack reverses its order


class MyQueue:

    def __init__(self):
        self.stack1 = [] #storing new inputs
        self.stack2 = [] #serving outputs


    def push(self, x: int) -> None:
        self.stack1.append(x)

    def pop(self) -> int:
        #reverse then pop 
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        return self.stack2.pop()

    def peek(self) -> int:
        #reverse then pop
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        return self.stack2[-1]
        

    def empty(self) -> bool:
        return not self.stack1 and not self.stack2
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()