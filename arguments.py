# positional argument order matters
# def __function12(a,b):
#     print(a,b)


# __function12(2,3)

# # default arguments okay
# # function parameter has a default values

# def function(a = " mourya"):
#     print(a)

# function()   

# # we can use keyword argument also
# # order does not matter okay
# def _function(a,b):
#     print(a,b)

# _function(b = 15,a = 16)    

# # variable length arguments we dont know how many values will come
# # * args stores value in tuple
def total(*numbers):
    print(str(numbers))


values = input("Enter the numbers").split()
total(*values)
total(1,2,3)
total(12,33,4,4)  

# # **kwarges keyword variable length arguments (**kwargs)
# #kwargs store value in dictionary 
# # when you pass key = value pairs
# # brother key means indicates gurutu and value means we know any values

# def details(**info):
#     print(info)

# details(name="mourya",age=20,course="bca")    