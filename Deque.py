class Deque :
    def __init__(self):
        self.items =  []

    def isEmpty(self):
        return len(self.items) == 0

    def insertAtEnd (self, value):
        self.items.append(value)

    def deleteAtFront(self):
        if(self.isEmpty()):
            raise Exception("Queue is Empty")
        else:
            return self.items.pop(0)

    def insertAtFront(self,value):
        self.items.insert(0,value)

    def deletionAtEnd(self):
        if(self.isEmpty()):
            raise Exception("Queue is Empty")
        else:
            return self.items.pop()


dq = Deque()
dq.insertAtEnd(10)
dq.insertAtFront(20)
dq.insertAtEnd(30)
dq.insertAtFront(50)
dq.insertAtFront(40)

print(dq.deleteAtFront())
print(dq.deletionAtEnd())
print(dq.deletionAtEnd())
print(dq.deletionAtEnd())
print(dq.deleteAtFront())
print(dq.deleteAtFront())
