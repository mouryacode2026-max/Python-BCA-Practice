
#takes one number return its square number

# def squareofinput(n):
#    # return n*n
#    return n**2 # like this is exponential technique this is also work n raised to the power okay like 5 raised to the power 5 this is also work
# # this is very important okay because of this is comes in exponential

# n = int(input("Enter the input:"))
# result = squareofinput(n)
# print(result)

# another way using class and objects
# class M:
#     def __init__(self,n):
#         # result = n*n
#         #self.result=n*n
        
#        # print(self.result)
    
#     def method(self):
#        print(self.result)

# n = int(input("Enter the input number:"))
# obj = M(n)  
# obj.method()

# another better design
# like single operations takes o(1) okay
# class M:
#     def __init__(self,n):

#         self.result=n
        
#        # print(self.result)
    
#     def method(self):
#         return n*n

# n = int(input("Enter the input number:"))
# obj = M(n)  
# print(obj.method())

# another approch use static and classmethod for this also works okay

# class A:
#     @staticmethod  # why this is better because no self or cls pure logic function cleaner & faster
#     def method(n):
#         return n*n
    
# print(A.method(5))

# class A:
#     @classmethod  # why this is better because no self or cls pure logic function cleaner & faster
#     def method(cls,n):
#         return n*n
    
# print(A.method(5))






            



