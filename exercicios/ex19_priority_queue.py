class PriorityQueue:
    def __init__(self):
        self.normal_queue = []
        self.priority_queue = []
    
    def enqueue(self, item, is_priority=False):
        if is_priority:
            self.priority_queue.append(item)
        else:
            self.normal_queue.append(item)
    
    def dequeue(self):
        if len(self.priority_queue) > 0:
            return self.priority_queue.pop(0)
        elif len(self.normal_queue) > 0:
            return self.normal_queue.pop(0)
        raise IndexError("Queue is empty")
    
    def is_empty(self):
        return len(self.priority_queue) == 0 and len(self.normal_queue) == 0
    
    def size(self):
        return len(self.priority_queue) + len(self.normal_queue)

if __name__ == "__main__":
    queue = PriorityQueue()
    
    queue.enqueue("Customer 1")
    queue.enqueue("Customer 2")
    
    queue.enqueue("Priority Customer 1", True)
    queue.enqueue("Customer 3")
    queue.enqueue("Priority Customer 2", True)
    
    print("Queue size:", queue.size())
    
    while not queue.is_empty():
        customer = queue.dequeue()
        print("Serving:", customer)
