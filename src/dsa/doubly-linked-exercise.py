class Node():
    def __init__(self, data=None, next=None,prev=None):
        self.data = data;
        self.prev = prev;
        self.next = next;

class DoubleLinkedList():

    def __init__(self):
        self.head = None

    def insert_at_begining(self,data):
        if self.head is None:
            node = Node(data,self.head,None)
            self.head = node
            return
        node = Node(data,self.head,None)
        # old self.head prev we need to assign new node
        self.head.prev = node
        self.head = node

    def insert_at_end(self,data):
        if self.head is None:
            node = Node(data,self.head,None)
            self.head = node
            return

        itr = self.head
        while itr.next:

            itr = itr.next

        # itr.data = data
        # itr.prev = itr.next
        # itr.next = None
        node = Node(data,None,itr)
        itr.next = node

    def insert_values(self,datalist):
        self.head =None
        for data in datalist:
            self.insert_at_end(data)

    def get_last_node(self):
        itr = self.head
        while itr.next:
            itr = itr.next
        return itr




    def print_forward(self):
        if self.head is None:
            print("Double linked list is empty")
            return
        itr = self.head
        while itr:
            print(itr.data,"->",end="")
            itr =itr.next
        print("None")

    def print_backward(self):
        if self.head is None:
            print("Doubly linked list is empty")
            return
        print("Doubleeee")
        itr = self.get_last_node()
        
        while itr:
            print(itr.data,"->",end="")
            itr=itr.prev

    def get_length(self):
        count = 0
        itr = self.head
        while itr:
            count +=1
            itr = itr.next
        return count

    def insert_at(self,index,data):
        if index > 0 or index >= self.get_length():
            raise Exception("Index Exceeds")
            return
        if index == 0:
            # node = Node(data,self.head,None)
            # self.head = node
            self.insert_at_begining(data)
            return

        itr = self.head
        count = 0
        while itr:
            if count == index-1:
                node = Node(data,itr.next,itr)
                itr.next =node
                if node.next:
                    node.next.prev =node

            itr = itr.next
            count += 1

    def remove_at(self,index):
        if index < 0 or index >= self.get_length():
            raise Exception("Index limit exceeds")
        if index == 0:
            self.head = self.head.next
            self.head.prev = None
            return
        count = 0
        itr = self.head
        while itr:
            if count == index-1:
            #    itr.next -> itr.prev.next
                itr.prev.next = itr.next
                if itr.next:
                    itr.next.prev = itr.prev
            itr = itr.next
            count += 1



if __name__ == '__main__':
    dll = DoubleLinkedList()
    # dll.insert_at_begining(10)
    # dll.insert_at_begining(20)
    dll.insert_values(["banana","mango","grapes","orange"])
    dll.print_forward()
    dll.print_backward()