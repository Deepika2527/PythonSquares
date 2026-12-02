bank = "SBI"                          # G: global

def atm_session():
    branch = "Hyderabad"              # E: enclosing (for show_details)

    def show_details():
        card = "Visa"                 # L: local
        print(card)                   # found in L
        print(branch)                 # not in L → found in E
        print(bank)                   # not in L, E → found in G
        print(len(card))              # len: not in L, E, G → found in B

    show_details()

atm_session()

'''Stops at the first match": the same name at several levels'''
x = "global"

def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)

    inner()

outer()
'''exp-3'''

name = "Global Deepi"

def outer():
    name = "Outer Deepi"

    def inner():
        print(name)

    inner()
    print(name)

outer()
print(name)