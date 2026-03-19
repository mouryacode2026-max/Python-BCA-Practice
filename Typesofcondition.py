# counter condition we already know how much time loop runs right
# you already know how much time its run before the excution we say this is counter loop okay
# count = 0
# while count < 5:
#     print("hello")
#     count +=1
    
# # Range based A loop that runs while a value stay inside the specified range

# num = 1

# while num >=1 and num <= 5:
#     print(num)
#     num +=1

# Exit based loop when we unknown the count unknown the input when user enter the specific value that time it exited okay

# num = 15

# while num !=0:
#     print(num)
#     num = int(input("Enter the number:"))

# print("until enter zero its going okay")    

# this is also range based (validation based okay) when its invalid the loop run when its valid that the time true and exit from the loop okay

# age = int(input("Enter the age"))
# if age >= 18 or age <= 1: 
#     print("your not invalid below the 1 age equal and above and equal to 18 age not include")
# else:    

#    print("age is valid because this is above the 1 and below the 18")    

# flag condition okay 

is_working = True

while is_working:

    print("working")
    user = input("hay say are you working or not:").lower()
    print ("working")
    if user == "no":
       is_working = True
       print(is_working)
       print("not working")
       break


       


