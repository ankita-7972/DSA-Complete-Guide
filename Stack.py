class stack:
    def __init__(self):
        self.s= []

    def length (self):
        return len(self.s)

    def push (self, value):
        # we can use insert method to adding the value of stack reverse manner
        # self.s.insert(0,value) 

        # we can use append method to adding the value of the stack in top to bottom manner 
        self.s.append(value)

    def  peek(self):
        if len(self.s) == 0:
            raise Exception ("stack is empty")
        else:
            return self.s[0]

    def pop (self):
         if len(self.s) == 0:
                raise Exception ("stack is empty")
         else:
             return self.s.pop(0)

stk = stack()
stk.push(10)
stk.push(20)
stk.push(30)

# print(stk.peek())
print(stk.pop())
print(stk.pop())
print(stk.pop())

# print(stk.peek())





            
              