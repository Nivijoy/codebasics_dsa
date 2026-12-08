stock_prices_array = []
stock_prices_dict = {}

with open("stock_prices.csv","r") as f:
    for line in f:
        tokens = line.split(",")
        days = tokens[0]
        price = float(tokens[1])
        stock_prices_array.append([days,price])
        stock_prices_dict[days] = price

print(stock_prices_array)
print(stock_prices_dict)


""" stock_prices as array consumes o(N) for n values to optimize we use dictionary 
    Dict used hash function - example u consider hash allocate 10 memory and randomly store
    stock prize vlaue to get index we use hash calcutaion if march 6 store in index 9
    we get index by calculation march 6 - unicodesum
    refer hash-table -calculation png 309%10 we assume 10 location get remainder as
    9 it stores in location 9

    Dict always take O(1) for search for beat cae O(1) for insert/delete

"""

# def get_hash_code(key):
#     h = 0
#     for char in key:
#         code = ord(char)
#         h += code
#     # asssume 100 as size
#     return h % 100

# print("Get hash code for nivi",get_hash_code('nivi'))


class HashTable:
    def __init__(self):
        self.MAX = 100
        self.arr = [None for i in range(self.MAX)]

    def get_hash_code(self,key):
        h = 0
        for char in key:
            code = ord(char)
            h += code
        # asssume 100 as size
        return h % self.MAX

    # array add & get
    # For Dict use setitem and getitem

    # def add(self,key,value):
    #     h = self.get_hash_code(key);
    #     self.arr[h] = value

    # def get(self,key):
    #     h= self.get_hash_code(key)
    #     return self.arr[h]

    def __setitem__(self,key,value):
            h = self.get_hash_code(key);
            self.arr[h] = value
    
    def __getitem__(self,key):
            h= self.get_hash_code(key)
            return self.arr[h]

    def __delitem__(self,key):
         h = self.get_hash_code(key)
         self.arr[h] = None 
    
t = HashTable()
# print(t.get_hash_code('06-Mar'))
# print(t.get_hash_code('March 6'))
# print(t.get_hash_code('06-Mar'))
# print(t.add('06-Mar',130))
# print(t.arr)
# print(t.get('06-Mar'))
# for dict replace addd nad get with set_itm and get_itm
t['march 6'] = 130
print(t['march 6'])
# it rnadomly shows 130 and arest of them are NOne
print(t.arr)

"""
    Hash table collision - In some cases smae index can be used so to avoid we use
    Linked list store in linked list method march6,310 -> march 17,211 (CHAINING)
     Big(O) - Average O(1),worst case O(N) , 
    another megod we check if any index occupied use remaining (LINEAR PROBING  )

"""
