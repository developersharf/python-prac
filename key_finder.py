# 40 Implement a stack using a list


"""
class Stack:
    def __init__(self):
        self.stack = []
    def is_empty(self):
        return len(self.stack) == 0
    def push(self,item):
        self.stack.append(item)
        print(f"{item} is pushed to stack")
    def pop(self):
        if self.is_empty():
            return "Stack is empty"
        return self.pop()
    def peek(self):
        if self.is_empty():
            return "Stack is empty"
        return self.stack[-1]
    def Size(self):
        return len(self.stack)

stack1 = Stack()
stack1.push(10)
stack1.push(20)
stack1.push(30)
print(f"Size of the stack1 is {stack1.Size()}")
stack1.peek()
stack2 = Stack()
print(f"Stack2 is empty? {stack2.is_empty()}")
stack2.push(40)
stack2.peek()
"""

#41 Implement Queue using list
"""
class Queue:
    def __init__(self):
        self.queue = []
    def is_empty(self):
        return len(self.queue) == 0
    def enqueue(self,item):
        self.queue.append(item)
        print(f"{item} is pushed to queue")
    def dequeue(self):
        if self.is_empty():
            return "queue is empty"
        return self.queue.pop(0)
    def peek(self):
        if self.is_empty():
            return "Stack is empty"
        return self.queue[0]
    def Size(self):
        return len(self.queue)

queue1 = Queue()
queue1.enqueue(10)
queue1.enqueue(20)
queue1.enqueue(30)
print(f"Size of the stack1 is {queue1.Size()}")
queue1.peek()
queue2 = Queue()
print(f"Stack2 is empty? {queue2.is_empty()}")
queue2.enqueue(40)
queue2.peek()
"""

