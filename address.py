# x = None # uninitialized stored in bss segment
# print(id(x))
# x = int(input("enter the age" ))  # reference means x pointing to the object
# print(id(x))
# print(x)  #  derefernence
# print(type(x))
# print(id(x))


# num1 = 10
# num2 = 10
# print(id(num1))
# print(id(num2))

# def function(x,y):
#     result= x + y
#     print(id(result))
#     return result
     

# result = function(num1,num2)    

# print(result) 
# print(id(result))


class Student:
    def __init__(self,name):
        self.Name = name
        print(id(self.Name))

s = Student("mourya")
print(s)
print(id(s))

         