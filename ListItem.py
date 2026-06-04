# thislist = ["apple", "banana", "cherry"]
# print(thislist[-3])

# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
# print(thislist[-4:-1]) 

# thislist = ["apple", "banana", "cherry"]
# if "apple" in thislist:
#     print("Yes, 'apple' is in the fruits list")

# thislist = ["apple", "banana", "cherry"]   #change value item
# thislist[1] = "blackcurrant"
# print(thislist)

# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]  #change value item
# thislist[1:2] = ["blackcurrant", "watermelon"]
# print(thislist)

# thislist = ["apple", "banana", "cherry"]  #change value item    
# thislist[1:3] = ["watermelon"]
# print(thislist)

# thislist = ["apple", "banana", "cherry"]  
# thislist.insert(2, "watermelon")  #insert item
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# thislist.append("orange")  #add item
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# thislist.extend(["orange", "mango", "grapes"])  #add list to list
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# thistule = ("orange", "kiwi", "melon")
# thislist.extend(thistule)  #add tuple to list
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# thislist.remove("banana")  #remove item
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# thislist.pop(1)  #remove item by index
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# del thislist[0]  #delete item by index
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# del thislist  #delete entire list

# thislist = ["apple", "banana", "cherry"]
# thislist.clear()  #clear list
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# for x in thislist:
#     print(x)

# thislist =["apple", "banana", "cherry"]
# for i in range(len(thislist)):
#     print(thislist[i])

# thislist = ["apple", "banana", "cherry"]
# i = 0
# while i < len(thislist):
#     print(thislist[i])
#     i = i + 1

# thislist = ["apple", "banana", "cherry"]
# [print(x) for x in thislist]

# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# newlist = []
# for x in fruits:
#     if "a" in x:
#         newlist.append(x)
# print(newlist)

# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# newlist = [x for x in fruits if "a" in x]
# print(newlist)

# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# newlist = [x for x in fruits if x != "apple"]
# print(newlist)

# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# newlist = [x for x in fruits]
# print(newlist)

# newlist = [x for x in range(10)]
# print(newlist)

# newlist = [x for x in range(10) if x < 5]
# print(newlist)

# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# newlist = [x.upper() for x in fruits]
# print(newlist)

# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# newlist = ['hello' for x in fruits]
# print(newlist)

# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# newlist = [x if x != "banana" else "orange" for x in fruits]
# print(newlist)

# thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
# thislist.sort()  #sort list
# print(thislist)

# thislist = [100, 50, 65, 82, 23]
# thislist.sort()  #sort list
# print(thislist)

# thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
# thislist.sort(reverse = True)  #sort list descending
# print(thislist)

# thislist = [100, 50, 65, 82, 23]
# thislist.sort(reverse = True)  #sort list descending
# print(thislist)

# def myfunc(n):
#     return abs(n - 50)
# thislist = [100, 50, 65, 82, 23]
# thislist.sort()  #sort list based on distance to 50
# print(myfunc(thislist[4]))

# thislist = ["banana", "Orange", "Kiwi", "cherry"]
# thislist.sort()
# print(thislist)

# thislist = ["banana", "Orange", "Kiwi", "cherry"]
# thislist.sort(key = str.lower)  #sort list ignoring case    
# print(thislist)

# thislist = ["banana", "Orange", "Kiwi", "cherry"]
# thislist.reverse()  #sort list ignoring case descending
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# mylist = thislist.copy()
# print(mylist)

# thislist = ["apple", "banana", "cherry"]
# mylist = list(thislist)
# print(mylist)

# thislist = ["apple", "banana", "cherry"]
# mylist = thislist[:]
# print(mylist)

# list1 =["a", "b", "c"]
# list2 = [1, 2, 3]
# list3 = list1 + list2  #join two lists
# print(list3)

# list1 =["a", "b", "c"]
# list2 = [1, 2, 3]
# for x in list2:
#     list1.append(x)  #add list2 to list1
# print(list1)

list1 =["a", "b", "c"]
list2 = [1, 2, 3]
list1.extend(list2)  #add list2 to list1
print(list1)

