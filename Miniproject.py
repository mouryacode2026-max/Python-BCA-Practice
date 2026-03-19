# MINI PROJECT PYTHON
menu = {"Mango":50,"apple":40,"sapotta":30,"bannana":50}
print("Welcome To Restaurent")
print("Mango : 50\napple : 40\nsapotta : 30\nbannana : 50")


order_total = 0
need = input("Enter the item which one you want = ")
if need in menu:
    order_total += menu[need]
    print("yes item is available", need)

else:
    print("no item is not available okay") 



need2 = input("Do you want other item = ")

if need2 in menu:
    order_total += menu[need2]
    print("yes your item {need2} available")

else:
    print("your item not available bro in second time")   

print("the total amount = ",order_total)         




