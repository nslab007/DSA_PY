from MyQueue import MyQueue
from Stack import Stack

queue = MyQueue()
queue.offer(1)
queue.offer(2)
queue.offer(3)


queue.print_()

un = queue.dequeue()
print(str(un))
queue.print_()


stack = Stack()
stack.push(1)
stack.push(2)
stack.push(3)

stack.print_()


un = stack.poll()
print(str(un))

un = stack.poll()
print(str(un))

stack.print_()
