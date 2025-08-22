class doublynode:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.previous=None

class DLL:
    def __init__(self):
        self.head=None

    def isempty(self):
        return self.head==None
    
    def atstart(self,data):
        new_node=doublynode(self,data)
        
        new_node.next=self.head
        self.head.previous=new_node
        self.head=new_node
        





        

