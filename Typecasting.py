# python implicit type casting which is done by the compiler

# a = 5
# b = 5.5
# c = a + b  # what happens this is automatically python converts okay int to float result is 10.5
# print(c)

# h = "1234" # we cannot add string to flaot or string to int we can add but in "123" or " 12.3" but the thing is it doesnt have any character okay like "45tt"
#  # string is a sequence of charater series okay 
# s = int(h) # it can only convert string is a integer okay this is only work explicitly but implicitly not working
# print(s)


# h = 45.6 # this is happen implicitly okay
# j = 67
# c = h + j
# print(c)



# # g = "hii12"
# # b = 345
# # k = g + b
# # print (k)

# # explicit type casting (Manual type casting okay make in brain okay)

# a = 5

# print("this is integer cannot concanate with string i will convert to string" + str(a*4)) # this is convert to string okay

# a = "5.0"
# k = float(a) # flaot is a number which is return the answer okay
# # k = float(a) # we can convert string to float like this okay manually keep it in mind okay
# #print("this is a string i want to convert to integer okay" + float(k) ) # this gives an error we cannot convert string to float expecially in + concanate

# print("this is a string i want to convert to integer okay" , float(k) ) # we can pass like this by using separator

# bro using bin() function gives binary degit of that value

# a = 15
# print(bin(a)) # bin is a inbuilt function it gives binary degit of a value which is 0b1111
# print(id(a))
# print(a)
# print(type(a))

# i will something import math class and use sqrt method

import math

print(math.sqrt(64))
print(math.pow(2,2))
print(math.floor(4.9))
print(math.floor(-4.5))
print(math.ceil(4.1))