
class doublynode:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.previous=None

class DLL:
    def __init__(self):
        self.head=None
    def display(self):
        current=self.head
        while current:
            print(current.data,end=" ")
            current=current.next

    def insertatbegining(self,data):
        a=doublynode(data)
        current=self.head
        current.previous=a
        a.next=current
        self.head=a

obj=DLL()
b=doublynode(10)
obj.head=b
c=doublynode(15)
c.previous=b
b.next=c
d=doublynode(20)
d.previous=c
c.next=d
obj.insertatbegining(5)
obj.display()

