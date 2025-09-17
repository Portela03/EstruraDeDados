class CircularQueue:
    def __init__(self, max_size):
        self.max_size = max_size
        self.queue = [None] * max_size
        self.head = 0
        self.tail = 0
        self.size = 0
    
    def enqueue(self, item):
        if self.size == self.max_size:
            self.head = (self.head + 1) % self.max_size
        else:
            self.size += 1
        
        self.queue[self.tail] = item
        self.tail = (self.tail + 1) % self.max_size
    
    def dequeue(self):
        if self.size == 0:
            raise IndexError("Queue is empty")
        
        item = self.queue[self.head]
        self.queue[self.head] = None
        self.head = (self.head + 1) % self.max_size
        self.size -= 1
        return item
    
    def is_empty(self):
        return self.size == 0
    
    def is_full(self):
        return self.size == self.max_size
    
    def get_queue(self):
        if self.is_empty():
            return []
        
        if self.tail > self.head:
            return self.queue[self.head:self.tail]
        else:
            return self.queue[self.head:] + self.queue[:self.tail]

if __name__ == "__main__":
    queue = CircularQueue(3)
    
    print("Adding 1, 2, 3:")
    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)
    print("Queue:", queue.get_queue())
    
    print("\nAdding 4 (should overwrite 1):")
    queue.enqueue(4)
    print("Queue:", queue.get_queue())
    
    print("\nRemoving front element:")
    queue.dequeue()
    print("Queue:", queue.get_queue())
    
    print("\nAdding 5:")
    queue.enqueue(5)
    print("Queue:", queue.get_queue())
