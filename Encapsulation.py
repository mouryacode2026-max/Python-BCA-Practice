# encapsulation in python

# class Student:
#     def __init__(self , hii, bii): # self referes to the current instance object in class
#         self.hii = hii
#         self.sai = bii
#         print(self.hii)
#         print(self.sai)
#         self.Name = "mourya"
#         self.__age = "bank details"  # make sure we cannot acesses private in outside the class

#         self._village = "personal details"

#     def show(self ):
#         simple = " hiii"
#         print("just for fun" + simple )
#         print("this is my public name" , self.Name , "okay ")   
#         print("this is my private details" , self.__age , " yes " )
#         print("this is my protected details" , self._village) 


# obj = Student(3,3)
# obj.show()
# print(obj.hii)
# print(obj.sai)

#  ABSTRACTION WHAT DOES IT MEAN ITS SHOWING ONLY NECESSARY DETAILS NOT SHOWING INTERNAL LOGIC

# from abc import ABC, abstractmethod

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass
# class Square(Shape):
#      def area(self):
#          print("area my area")

# s = Square()
# s.area()         



       