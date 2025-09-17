class Stack:
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def is_empty(self):
        return len(self.items) == 0

def is_balanced(expression):
    stack = Stack()
    
    for char in expression:
        if char == '(':
            stack.push(char)
        elif char == ')':
            if stack.is_empty():
                return False
            stack.pop()
    
    return stack.is_empty()

# Example usage
if __name__ == "__main__":
    expressions = [
        "(())",
        "((()))",
        "(()",
        ")(",
        "(()))",
    ]
    
    for expr in expressions:
        result = is_balanced(expr)
        print(f"Expression {expr} is {'balanced' if result else 'not balanced'}")
