x = 1


# while x <10:
#     print('X:', x)
#     x+=1
#     if(x==5):
#         continue
#     print("Accepted")





# x = 1
# while x < 10:
#     if x == 5:
#         continue        # skips the update below!
#     print("X:", x)
#     x += 1

for i in range(1, 6):
    if i == 3:
        continue
    print(i)
i = 0
while i < 5:
    i += 1
    if i == 3:
        continue
    print(i)
print('break')
for i in range(1, 11):
    if i == 6:
        break
    print(i)

print("Stopped")

students = ["Ravi", "Anu", "Deepi", "Kiran", "Sita"]

for student in students:
    print("Checking:", student)
    if student == "Deepi":
        print("Found Deepi!")
        break
    