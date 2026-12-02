lists = ["Hello","world"]
for lst in lists:
    print(lst)

name = "Python"
for n in name:
    print(n)

projects = ["...", "...", "..."]
print(projects)
for p in projects:
    print(p)



print("Range")
for i in range(5):
    print(i)
for i in range(1,6):
    print(i)
for i in range(1,11,2):
    print(i)
for i in range(1,4):
    print(i* "*")
for m in range(1,11):
    print(f" 2 * {m} = {2*m}")
for m in range(1, 11):
    print(m * 2 == m)
marks = [80, 35, 95, 40]

for mark in marks:
    if mark >= 50:
        print("Pass")
    else:
        print("Fail")
ages = [12, 20, 17, 30]

for age in ages:
    if age >= 18:
        print("Adult")

projects = ["Portfolio Website", "Recipe App", "Library System"]
for skill in projects:
    print("Project :", skill)