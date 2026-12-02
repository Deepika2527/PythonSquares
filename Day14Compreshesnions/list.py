let = [10,20,30]
double = []

for l in let:
    double.append(l*2)
print(double)


print("using comprehension")
res = [a*2 for a in let]
print(res)

names = ["ravi", "anu", "deepi"]
upper = [n.upper() for n in names]
print(upper)              # ['RAVI', 'ANU', 'DEEPI']

lengths = [len(n) for n in names]
print(lengths)            # [4, 3, 5]

squares = [x * x for x in range(1, 6)]
print(squares)            # [1, 4, 9, 16, 25]


names = ["  Ravi ", "ANU", " deepi"]
# clean =[]
# for n in names:
#     clean.append(n.strip().lower())
clean = [n.strip().lower() for n in names]
print(clean)     # ['ravi', 'anu', 'deepi']


history = [1000, -500, 2000, -300, 700]

res = [i for i in history if i>0]
print(res)

print("using if else")



deposit = [n  if n>0 else "it is less than 0" for n in history]
print(deposit)


evens = [n if n%2==0 else 0 for n in range(1,10)]
print(evens)
'''Pattern	Position	                        Effect	Output length
[x for x in lst if cond]	                    if at the end	filters, so some items are skipped	can be shorter
[a if cond else b for x in lst]	                if/else at the front	chooses a value for every item	always the same length'''



print("Nested list..")
statement = [
    ["01-Dec", "Deposit", 1000],
    ["02-Dec", "Withdraw", 500],
    ["03-Dec", "Deposit", 2000],
]
result = [data[0] for data in statement]
print(result)

# for i in statement:
#     if(statement[i]== "deposit"):
#         print(i)
