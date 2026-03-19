# class S:
#     def __init__(self,name,age): # __init__ is a inbuilt method
#         self.Name = name
#         self.age = 20

#     def inherited(self):
#         print("parent showing")
#         print("super inherite method and aslo constructor in python") 
#     def display(self):
#         print("hii")       

# class A(S):
#     def __init__(self,Name,age):
#         super().__init__(Name,age)    #calls the parent __init__
#         print("child showing")
#         print("child constructor can asses by using superkeyword")
#     def inherited(self):  # this is also best example for method overriding okay
#         print("this is derived class this is inherit from parent class okay")    
#         super().inherited()
#         super().display()


# obj = A("mourya","20") 
# obj.Name = "arya"
# obj.age = 21
# print(obj.age)
# print(obj.Name)  

# obj2 = A("hii",44)
# obj2.Name = "suresh"
# obj2.age = 40
# print(obj2.Name)
# print(obj2.age)

# obj2.inherited() # this is by using super in method
# obj2.display()

# obj2.Name = "mohan"
# print(obj.Name)
# del obj2.Name
# del obj2.age
#  # it will delete that is delete keyword in python
        

# match is work like switch keyword we use match keyword
# in python match is work with any type whether it is string or int float also possible
# age = 20
# match age:
#      case 2500:
#          print("this is my value")
#      case 100:
#           print("this is a value")
#      case 20:
#           print("this is my real value okay",age)         