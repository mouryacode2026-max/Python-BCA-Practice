# class Python:
#   def __init__(self, age):
#       self.age = age
#   def instance(self):
#    # print("iam from instance variable by using self where to show object data so we are using self inthis method")
#    # print("actually self is not a keyword we can give any name instead of self " + self.age)
#    print(self.age)

# obj = Python(20)
# obj. instance()

# class Identation:
#     for i in range(0,5):
       
#         if i == -1:
#            print(i)
#         else:
#             print(" not this is not equal")
#             break
           
         

# class M:
#      def method(self):
#         print("1234ufj")

#      def display(self):
#            print(5+5)
        
# obj = M()
# obj.method()
# obj.display()

# static variable

# age = 20 #global variable
# class K:
#    xy2 = "Mourya" # static variable belongs to class
#    @classmethod
#    def display(cls):
#         print(cls.xy2)  # static variable ge matra itarahada rules instance method alli self.xy2 and static method alli A.xy2
#         print(age)
# print(age)
# K.display()          


# multiple inheritance in python

# class A:
#     age = 20
#     @classmethod
#     def method1(cls,age):
#         cls.age = age
#         print(A.age) # objec ge first priority kodutte ayta
#         print("iam base class")  # two parent class one derived class okay


# class B:
#     def method2(self):
#         print("iam derived class")
# class C(A,B):
#     def method(self):
#         print("iam child class")

# obj = C()
# C.method1(55)
# C.method2(4) # actually instance method calling with class not possible but it ask parameter
# obj.method()       
                    
# type casting in python
# x = 20.5
# y = 44  # pythan converted int to float auotomatically
# z = x + y
# print(z )
# print(type(z))

# # explicit

# x = 10
# y = float(x)
# print(y)
# print(type(y))

# k = 20 
# y = str(k)
# print(y + "is the number")
# print(type(y))

b = 15
c = b

print(b)
print(c)
