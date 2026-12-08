temp_array =[]
temp_dict= {}
with open("assets/nyc_weathers.csv", "r") as f:
    for line in f:
       tokens = line.split(",")
       days = tokens[0]
       temp = tokens[1]
       print(f"Days: {days}, Temp: {temp}")
       temp_array.append(int(temp))
       temp_dict[days] = temp

print(temp_array)
print(temp_dict)
   
# class HashTable:
#     def __init__(self):
#         self.MAX = 100
#         self.arr =[None for i in range(1,self.MAX)]
    
#     def get_hash_code(key,self):
#         h = 0
#         for char in key:
#              h += ord(char)
#         return h % self.MAX

#     def get_avearge_temp_first_week(self):
#         total = 0;
#         for i in range(0,7):
#             total += int(temp_array[i][1])
#         return total / 7
#     def max_temperature(self):
#          max_temp = 0
#          for i in range(0,len(temp_array)):
#             if temp_array[i] is not None:
#                if int(temp_array[i][1]) > max_temp:
#                    max_temp = int(temp_array[i][1])
#          return max_temp

# t  = HashTable()
# print(t.get_avearge_temp_first_week())
# print(t.max_temperature())
print(temp_array[0:7])
average = sum(temp_array[0:7])/7
print(f"Average temperature for first week: {average}")
print(f"max temperature {max(temp_array[0:10])}")

print(f"{temp_dict['Jan-09']}, {temp_dict['Jan-04']}")



poem_dict = {}
poem_path = "assets/poem.txt"

with open(poem_path,"r") as f:
    # print(f"Reading poem from {poem_path}",f)
    for line in f :
        # print(line.split(" "))
        for word in line.split(" "):
            word = word.strip().lower()
            # print(poem_dict)
            if word in poem_dict:
                poem_dict[word] += 1
            else:
                poem_dict[word] = 1

print(poem_dict)



class HashTable:
    def __init__(self):
        self.MAX = 10;
        self.arr = [None for i in range(self.MAX)]
    
    def get_hash_code(self,key):
        ch = 0
        for char in key:
            ch += ord(char)
        return ch % self.MAX
    def __setitem__(self,key,value):
        h = self.get_hash_code(key)
        # chaining
        # for idx,element in enumerate(self.arr[h]):
        #     if len(element)==2 and element[0] == key:
        #         self.arr[h][idx] = (key,value)
        #         return
        # self.arr[h].append((key,value))
        # Linear probing
        if self.arr[h] is None or self.arr[h][0] == key:
            self.arr[h] = (key,value)
        else:
            new_slot = self.find_slot(key,h)
            self.arr[new_slot] = (key,value)

    def __getitem__(self,key):
        h = self.get_hash_code(key)

        # chaining
        # for element in self.arr[h]:
        #     if element[0] == key:
        #         return element[1]
        # raise KeyError(key)
        if self.arr[h] is None:
            raise KeyError(key)
        prob_range = self.get_prob_range(h)
        for index in prob_range:
            if self.arr[index] is None:
                raise KeyError(key)
            if self.arr[index][0] == key:
                return self.arr[index][1]

    def get_prob_range(self,index):
        return [*range(index,len(self.arr))] + [*range(0,index)]

    def find_slot(self,key,index):
        prob_range = self.get_prob_range(index)
        print(f"prob_range: {prob_range}")
        for index in prob_range:
            if self.arr[index] is None  or self.arr[index][0]== key:
                return index
    def __delitem__(self, key):
        h = self.get_hash_code(key)
        prob_range = self.get_prob_range(h)
        for prob_index in prob_range:
            if self.arr[prob_index] is None:
                return # item not found so return. You can also throw exception
            if self.arr[prob_index][0] == key:
                self.arr[prob_index]=None
        print(self.arr)


t = HashTable()
t["march 6"] = 20
t["march 17"] =  88