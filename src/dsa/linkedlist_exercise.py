class Node:
    def __init__(self,data,next=None):
        self.data = data
        self.next = next

class LinkedList:

    def __init__(self):
        self.head = None

    def insert_to_end(self,data):
        if self.head is None:
            node = Node(data)
            self.head = node
            return

        itr = self.head
        while itr.next:
            itr = itr.next

        itr.next = Node(data)

    def print(self):
        if self.head is None:
            print("Linked list is empty")
            return

        itr = self.head
        while itr:
            print(itr.data,"--->",end ='')
            itr = itr.next
        print("")

    def insert_values(self,data_list):
        for data in data_list:
            self.insert_to_end(data)

    def insert_after_value(self,data_after,data_to_insert):
        # Search for first occurance of data_after value in linked list
        # Now insert data_to_insert after data_after node
        if self.head is None:
            node= Node(data_to_insert)
            self.head = node
            return
        itr = self.head
        count = 0
        while itr:
            if itr.data == data_after:
                self.insert_at_index(data_to_insert,count+1)
            count += 1
            itr = itr.next

    def get_length(self):
        count = 0
        itr = self.head
        while itr:
            count += 1
            itr = itr.next
        return count

    def insert_at_index(self,data,index):
        if index < 0 or index >= self.get_length():
            print("Invalid Index")
            return 
        if index == 0:
            node = Node(data)
            self.head =node

        count = 0
        itr = self.head
        while itr:
            if count == index-1:
                itr.next = Node(data,itr.next)
            itr = itr.next
            count += 1

    def remove_by_value(self,data):
        if self.head is None:
            raise Exception("Linked list is empty")
            return
        if self.head.data == data:
            self.head = self.head.next
            return
        itr = self.head
        while itr.next:
            if itr.next.data == data:
                itr.next = itr.next.next
                break;
            itr = itr.next


if __name__ == "__main__":
    ll = LinkedList()
    # ll.insert_to_end(20)
    ll.insert_values(["banana","mango","grapes","orange"])
    ll.print()
    ll.insert_after_value("mango","apple") # insert apple after mango
    ll.print()
    ll.remove_by_value("orange") # remove orange from linked list
    ll.print()
    ll.remove_by_value("figs")
    ll.print()
    ll.remove_by_value("banana")
    ll.remove_by_value("mango")
    ll.remove_by_value("apple")
    ll.remove_by_value("grapes")
    ll.print()





