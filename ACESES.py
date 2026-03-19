# public is simple default in python
# private is using __ two undrscore afterward of self
# protected is using _ one underscore

class H:
    age = 20
    def __init__(self): # default constructor
        self.__marks = 90 # private
        self.hii = "hii"  # public
        self._HR = "mourya" # protected only one underscore

    def method(self):
        print(self.__marks)
        print(self._HR)

    def _protectedmethod(self):
        print("this is protected method i can call in the child class")    

obj = H()
obj.method()
obj._protectedmethod()
#print(obj.__marks) # outside the class privatenot accessing
print(obj.hii) # this accessible because public
print(obj._HR) # protected also usable outside the class

# protected now iam using
class G(H):
    def __init__(self):
        super.__init__()

    def method2(self):
        print("finaly iam protected acessed in child class" + self._HR)    

obj2 = G()
obj2.method2()
        



        