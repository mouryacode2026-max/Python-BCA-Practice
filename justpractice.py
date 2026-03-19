def hii ():
    Name = 99
    Name = "Mourya"
    print(Name)

hii()  

x = 5
y = 5
assert 5 > 0  # this technique only use for debugging crash okay
print("yes")

if x is y:  # it checks identity memory address okay
    print("both are pointing to the same objects means tagging to the same memory location")

listitems = list(map(int,input("Enter the list values:").split()))
print(listitems)
