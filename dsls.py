from collections import deque

class Node:
    """A single node in a linke list."""

    def __init__(self, value):
        self.value = value  # The data this node holds
        self.next = None    # Reference to the next node (none = end of chain)

    def _repr__(self):
        return f"Node ({self.value})"
    
class LinkedList:
    """A singly linked list."""

    def __init__(self):
        self.head = None # The list starts empty -> no nodes yet

    def insert_at_beginning(self, value):
        """Add a new node at the front of the list. O(1) time. Constant."""
        new_node = Node(value)
        new_node.next = self.head # New node points to the old head
        self.head = new_node      # New node becomes the new head

    def insert_at_end(self, value):
        """Add a new node at the end of the list. O(n) time. linear. - must walk to the end."""
        new_node = Node(value)
        if self.head is None: # if the list is empty, new node is the head
            self.head = new_node
            return
        current = self.head
        while current.next: # Walk to the last node
            current = current.next
        current.next = new_node # Last node now points to the new node

    def display(self):
        """Prints the list in a readable format."""
        elements = []
        current = self.head
        while current:
            elements.append(str(current.value))
            current = current.next
        print(" -> ".join(elements) + " -> None ")

    def search(self, target):
        """Find a value in the list. Return True/False. O(n) time."""
        current = self.head 
        while current:
            if current.value == target:
                return True
            current = current.next
        return False
    
    def delete(self, target):
        """Remove the first node with the given value. Return True if found, False if not."""
        if self.head is None:
            return False
        if self.head.value == target:
            self.head = self.head.next 
            return True

        current = self.head
        while current.next:
            if current.next.value == target:
                current.next = current.next.next
                return True
            current = current.next
        return False

    def length(self):
        """Return the number of nodes in the list. O(n) time."""
        count = 0 
        current = self.head
        while current:
            count += 1 
            current = current.next
        return count

    def to_list(self):
        """Convert the linked list to a Python list. Returns a list of values."""
        result = []
        current = self.head 
        while current:
            result.append(current.value)
            current = current.next
        return result
    

def is_balanced(text):
    """Return True if all brackets in text are properly matched.
    Handles: (), [], {}
    """
    stack  = []
    matching = {
        ")": "(",
        "]": "[",
        "}": "{"
    }
    for char in text:
        if char in "([{":
            stack.append(char)

        elif char in ")]}":
            if len(stack) == 0:
                return False
            top = stack.pop()
            if top != matching[char]:
                return False

class TaskProcessor:
    def __init__(self):
        self.queue = deque()
    
    def add_task(self, name):
        self.queue.append(name)
        print(f"Added name: {name}")
    
    def proccess_next(self):
        if len(self.queue) == 0:
            return None
        task = self.queue.popleft()
        return task
    



my_list = LinkedList()
my_list.insert_at_beginning(3)
my_list.insert_at_beginning(2)
my_list.insert_at_beginning(1)
my_list.insert_at_end(4)
my_list.display()

print(my_list.search(5))

ll = LinkedList()
for val in [10, 20, 30, 40, 50]:
    ll.insert_at_end(val)

ll.display()           # 10 -> 20 -> 30 -> 40 -> 50 -> None
print(ll.length())     # 5
ll.delete(30)
ll.display()           # 10 -> 20 -> 40 -> 50 -> None
print(ll.to_list())    # [10, 20, 40, 50]



# STACK: Last In, First Out. LIFO

stack = []

stack.append("page_1")  # Vist page 1
stack.append("page_2")  # Vist page 2
stack.append("page_3")  # Vist page 3

print("Stack:", stack)

back = stack.pop() # Go back - removes the most recent
print("Clicked back on page:", back)
print("Stack now:", stack)

# Que -- First in, First Out. FIFO

queue = deque()

queue.append("customer_1") # Customer 1 joins the line
queue.append("customer_2") # Customer 2 joins the line
queue.append("customer_3") # Customer 3 joins the line

print("Queue:", list(queue))

served = queue.popleft() # serve the first customer 
print("Served:", served)
print("Queue now:", list(queue))

print(is_balanced("()"))            # True
print(is_balanced("({[]})"))        # True
print(is_balanced("(]"))            # False
print(is_balanced("([)]"))          # False
print(is_balanced("hello (world)")) # True

processor = TaskProcessor()
processor.add_task("brush teeth")
processor.add_task("do laundry")
processor.add_task("study")

print(processor.proccess_next())
print(processor.proccess_next())
print(processor.proccess_next())
print(processor.proccess_next())
