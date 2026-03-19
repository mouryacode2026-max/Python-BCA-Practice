# s = "hii"
# #s[0] = "H"  # because it cannot updateable and addable
# s = s + "H" # if you want to add but old objects not modified and not touched
# print(s.rjust (5)) # this methods only using in string okay it gives space whatever the number we enter okay
# print(s.ljust (5,'*')) # only work on strings okay

# dictionary and tuple and set mutable datatypes in python we can do modify and changes okay

# s = {'number':1,'number2':2}
# s["number3"] = 3
# del s["number2"]

# # upadate mutable menas we can do anything whether insert delete or update so on
# s['number3'] = 555
# print(s)

# two keywords arguments okay
# print("hii", end = "@")
# print("mourya")

# print("mourya","arya","shourya","iashwarya", sep = '  -  ')

# a = 10 
# b = 20
# # assert b < a
# # print("b is lesser than a") # it giving asertion error okay assert always use for programmer mistake if conditon user mistake
# # # assert is a keyword once it false it doesnt move forward okay
# assert a < b
# print('a is lesser than b okay')

# now iam going to use some keyword okay

# a = 32 # a is erased automatically gc
# b = 32

# if a is b:
#     print("yes ") # if is this in same memory we use is keyword okay
# else:
#     print("no") 

# a = 6
# b = a
# if  a is b:
#     print("yes")
# else:
#     print("no")         
# a,b = b,a # it s going to swap
# print(a,b)

# c = 10
# b = 20
# if not c is b:
#     print("yes this two values are different okay")
# else:
#     print("no")  

# now iam going to use keywords
# yield sends value one by one but return sends all values at one
# def function(): # yield in kannada illuvari
#     yield 1
#     yield 2
#     yield 3

# result = function() # it generate only object not a real value okay
# print(next(result))
# for i in result:
#     print(i)
# print(result)

# # raise keyword if they error
# a = -4
# b = 0
# if a < b:
#     raise ValueError("something went wrong") # raise job is produce an error stop the program flow okay
