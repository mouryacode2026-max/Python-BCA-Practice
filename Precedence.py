# lets practice which operator have first priority
# a = 25 + 5 / 2  # i expected 15 but its gives 27.5 because of we must know which one is first preceded okay
# print(a)

# a = (25 + 5) / 2 # now its giving correct because of precede okay
# print(a)

# b = 4 * 4 / 2 # multiplication and division both are same precedence okay * / % 
# print(b)
# b = 4 / 2 * 4
# print(b)

# now iam going to do escape characters okay keep it in mind
# escape character using only inside the character

# print('hello world')
# print("hello \nworld") # it go to next line hello than world
# print("hello\tworld") # tab gives space between two worlds like hello  world space this is useful when manullay doing space its going to useful

# # here  also useful to next line addition it is also possible
# c = 22 + 44 + \
#     4 + 55

# print(c)

# print("hello\\mourya\\arya")  # double slash using for is used to represent a single backslash in a string okay
# print("hello\'hii")  # single slash not showing okay
# print("hello\t\'\tmourya") 
# print("hello\t\'\tmourya")
# print("\\") # if you give two slash no errors but if you give one \ it will through error okay output come \
# print("hii\"  how\" ")
# print('hello \r world') # Carriage return  it shows only world \r moves cursor to first okay only show world
# print('hello \b world') # backspace okay
# print('hello\bworld') # output hellworld because this is backspace o is gone okay o gone
# print('hello \fworld') # form feed this is also work like \n type okay
# print("hello\amourya") # Sound alert # it depend on the system it give sound okay
#print('hii"')

# for loop we can use varaities okay
# we can make for loop varaitie okay

# for i in [1,22,3,4]:
#     print(i)
    
# print()

# # enumerator
# v = [ 5,6,7,5,4]

# for i,v in enumerate(v):
#     print(i,v)    

# # zip loop
# # this loop only work for list
# # zip is used for pair elements of multiple iterables
# names = ['mourya','shourya','arya']
# marks = [50,40,80]
# for name,mark in zip(names,marks):
#     print(name,mark)   
# 

# just pracice okay

# l = [34,4,5,4,6] *3
# g = ['mourya','arya','shourya'] + [20,30,40,50]
# print(g)
# for k,m in zip(l,g):
#     print(k,m)

# print(l.index(34))
# print(l.append("hii"))
# print(l.insert(1,100))   # insert method set the value of specific index also mention in runtime
# print(l.remove(4)) 

# print(l.count(4)) # count means find occurence something
# print(len(l)) # length of the string
# print(l)

# dictionaries
# dic ={'mourya':20,'arye':23,'shourya':19}
# for i in dic.keys():
#     print(i)

# for i in dic.values():
#     print(i)   

# for i in dic.items(): # it give both keys and corresponding values
#     print(i)    


# most packing and unpacking the concept same in some languages but using different
# packing = [12,3,4,5,6]
# packing.remove(4)
# packing.append(500)
# print(packing)

# #unpacking concept
# # every differnet variables having in its own value
# a,b,c = [55,6,7]
# print(a)
# print(b)
# print(c)


# # swaping like
# a = 5
# b = 30
# print("when first",a,b)
# a,b = b,a # we can swap in python like this
# print("then after",a,b)

# using global keyword its modifying the local variable lets go and do how it work
# def function():
#     global insidethefunction
#     insidethefunction = "son" # its showing son because global not given a chance to modify on ouside okay

# insidethefunction = "dad"
# function()
# print(insidethefunction)

# without the global 
# def function():
#     insidethefunction = "son" # its showing son because global not given a chance to modify on ouside okay

# insidethefunction = "dad" # its showing only because iam not used the global keyword
# function()
# print(insidethefunction)

    



