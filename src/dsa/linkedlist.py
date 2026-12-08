
class Node:
    def __init__(self,data,next=None):
        self.data = data;
        self.next = next;

class LinkedList:
    def __init__(self):
        self.head = None;

    def insert_at_begging(self,data):
        node =Node(data,self.head)
        self.head = node;

    def print_list(self):
        if self.head is None:
            print("Linked List is empty")
            return

        itr = self.head          # walk with a temporary pointer, never move self.head
        while itr:
            print(itr.data, "->", end='')
            itr = itr.next
        print("None")

    def insert_to_end(self,data):
        if self.head is None:
            node = Node(data)
            self.head = node
            return
        itr = self.head

        while itr.next:
            # we get last node of linked list with data bit next is none we can assign next to node we insert
            itr = itr.next

        node = Node(data)
        itr.next = node

    def insert_values(self,data_list):
        self.head = None
        for data in data_list:
            self.insert_to_end(data)

    def get_length(self):
        count =0;
        itr = self.head
        while itr:
            count += 1
            itr = itr.next
        return count

    def remove_at_index(self,index):
        #  = condiftion index start at 0
        if index < 0 or index >= self.get_length():
            raise Exception("Invalid Index")
        if index == 0:
            self.head = self.head.next
            return
        count = 0
        itr = self.head
        while itr:
            # why index-1 because we already handled 0 th case so count 0 points from 1 so index-1
            if count == index-1:
                itr.next = itr.next.next
                break;
            itr = itr.next
            count += 1

    def insert_at_index(self,index,data):
        # index == length is allowed: it appends at the end
        if index < 0 or index > self.get_length():
            raise Exception("Invalid Index")
        if index == 0:
            # new node points to the old head, so the rest of the list is kept
            self.head = Node(data, self.head)
            return
        count = 0
        itr = self.head
        while itr:
            # stop at the previous element (index-1) and put the new node after it
            if count == index - 1:
                itr.next = Node(data, itr.next)
                break
            itr = itr.next
            count += 1
        


if __name__ == "__main__":
    linked_list = LinkedList()
    # linked_list.insert_at_begging(10)
    # linked_list.insert_at_begging(20)
    # linked_list.insert_at_begging(30)
    # linked_list.insert_to_end(40)
    linked_list.insert_values(["banana","mango","grapes","orange"])
    linked_list.print_list()
    
    # linked_list.remove_at_index(2)
    linked_list.insert_at_index(1,"figs")
    linked_list.insert_at_index(2,"jack_fruitd")
    

    linked_list.print_list()
