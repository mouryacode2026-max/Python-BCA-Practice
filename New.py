class Parent:
    def __init__(self):
        self._salary = 50000  # protected acessing in child class
        self.hii()

    def _method(self):    # protected method
        print("hii iam mourya")  
    def __private_method(self):
        print("iam private method")

    def public_method(self):
        self.__private_method() 
        
    def hii(self):
        print("i can call method inside the constructor there is not problem")      
    

obj2 = Parent() 
obj2.public_method()
obj2._method()          

class Child(Parent):
    def display(self):
        print(self._salary) 



obj = Child ()
obj._method()
obj.display()      


    

