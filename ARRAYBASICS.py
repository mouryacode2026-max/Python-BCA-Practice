# in list it takes any type whether int string or char whatever the byte is okay

# l = [1,2,3 , " mourya ",5.55,'c',4]

# for i in l: # this kind of loop not run with indexes it directly move towards the value okay
#    print(l) #  give me each value and stored in the list direct take values and show
   
# for i in range(len(l)): # this is go with indexes we must include to show l[i] this one okay len is a function
#    print(l[i])   # this is index based  loop okay

# if you want this both loop we use enumerate()
# index(position) and element value

# l = ["a",2,3.5]
# for i,r in enumerate(l):  # this is very important this give index as well as element value okay
#     print(i,r)


# l = ["a",2,3.5]  # start variable start with 1
# for i,r in enumerate(l,start=1):  # this is very important this give index as well as element value okay
#     print(i,r)    


 #$$$$$$$$$$ now i will import real array in module do real operation okay

# from array import array

# val = array('i',[1,2,3,5])  # i is type of integer it only takes integer okay make it in brain
# for i in range(len(val)):
#     print(val[i])

# from array import array

# val = array('i',[])  # i is type of integer it only takes integer okay make it in brain
# # now iam just asking for user input okay 

# n = int(input("Enter  the size you want from user"))
# for i in range(n):  # value inserted here okay from the user asking for input done keep it in brain
#     x = int(input("Enter the next number=:")) # why we take x because we taking input from the user okay keep it in brain
#     val.append(x)

# for i in range(len(val)): 
#     val.reverse()   # reverse method doing reverse the array okay keep in mind 
#     print(val[i])

# import array

# val = array.array('i',[])  # i is type of integer it only takes integer okay make it in brain
# # now iam just asking for user input okay 
# n = int(input("Enter  the size you want from user"))
# for i in range(n):  # value inserted here okay from the user asking for input done keep it in brain
#     x = int(input("Enter the next number=:")) # why we take x because we taking input from the user okay keep it in brain
#     val.append(x) 


# for i in range(len(val)):  
 
#     print(val[i])

li = [2,14,"mourya"] # mutable we can change or we can do anything i want okay

lii = False
lio = "kk"
if lio: # flag condition this is only use for we already know it gonna ture or false
    lii = True
    print(lii)
else:
    lii = False   
    print(lii) 


li.pop() # this pop ups the last value okay 
li.append("shourya")

print(len(li)) # this is only return length not any modification happen okay

print(li)