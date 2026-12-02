l = [1,2,3,4,20.0,12,15]
print(l)
print("Length",len(l))
l.pop()
print(l)
print(l.pop())
print(l)
l.pop(3)
print(l)
print("=========================")
l2 = [1,2,9,3,4,2,9,8,9]
l2.remove(1)
print(l2)
l2.remove(2)
print(l2)
# l2.remove(7)
# print(l2)

print("------------------------------")
l3 =["",True,90.6,12+5j,34]
print(l3)
# print(l3.clear())
l3.clear()
print(l3)

fruits = ["apple", "mango", "banana", "kiwi"]

last = fruits.pop()        # removes "kiwi", returns it
fruits.remove("apple")     # removes by value
del fruits[0]              # removes "mango" by position, returns nothing
print(fruits)              # ['banana']