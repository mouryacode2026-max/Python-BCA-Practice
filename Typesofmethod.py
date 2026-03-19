# instance method the method must having objects
# class M:
#     def method(self,name):
#         print("my name is " + name)


# obj = M()
# obj.method("mourya")
# obj.method("arya")
# obj.method("naveen")
# obj.method("mohan")
# obj.method("krishna")

# class method okay


#class A:
  #  @classmethod
   # def display(cls,a,b):
       # return a+b

  
#print(A.display(5,5))
#print(A.display(56,7))

# static method

# class C:
#     @staticmethod
#     def show():
#         a=5
#         b=6
#         print(a+b)

# C.show()  



#   this is independent function without creating object we can call the function okay this independdent without class
# 
def function(a,b):
    return a/b   


result = function(5,5)
print(result)