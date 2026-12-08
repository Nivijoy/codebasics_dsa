"""
Hash Table implementation with collision handling using chaining.
Chaining (linked list) is a method of handling collisions in hash tables. In this approach, each slot in the hash table contains a linked list (or another data structure) that holds all the key-value pairs that hash to the same index. When a collision occurs (i.e., two keys hash to the same index), 
the new key-value pair is simply added to the linked list at that index.
"""


class HashTable:
    def __init__(self):
        self.MAX = 10
        # each slot is a list (a "chain"), so keys that collide can share a slot
        self.arr = [[] for i in range(self.MAX)]

    def gethashcode(self,key):
        h = 0;
        for ch in key:
            h += ord(ch)
        return h % self.MAX

    def __setitem__(self, key, value):
        h = self.gethashcode(key)
        found = False
        for idx,element in enumerate(self.arr[h]):
            if len(element) ==  2 and element[0] == key:
                self.arr[h][idx] = (key,value)
                found= True
                break;
        if not found:
            self.arr[h].append((key,value))

    def __getitem__(self, key):
        h = self.gethashcode(key)

        for element in self.arr[h]:
            if element[0] == key:
                return element[1]
        raise KeyError(key)

    def __delitem__(self, key):
        h= self.gethashcode(key)
        for index,element in enumerate(self.arr[h]):
            if element[0] == key:
                del self.arr[h][index]
        


t = HashTable()
t["march 6"] = 130
t["march 6"] = 135
t["march 8"] = 130
t["march 9"] = 132
t["march 10"] = 133
t["march 11"] = 134
print(t["march 9"])
print(t["march 10"])
# it rnadomly shows 130 and arest of them are NOne
print(t.arr)
