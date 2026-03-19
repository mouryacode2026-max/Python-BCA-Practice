v = "bii"
class Inheritance:
    var = "how are you"  # static variable in memory only one time memory is create
    def method(self,king):
        self.king = king
        print(v + " iam going to college")
        print(self.var + "iam doing well")
        print(self.king)

    @classmethod
    def classmethod(cls): # we used for handle class level data ella object ge common iruva value change madokke
        print(cls.var)
       
    @staticmethod    #this usually we call decorator
    def belongstoclass():
       print("hello")


Inheritance.belongstoclass() # without self or cls this not takes anything object creation also work not preffered
Inheritance.classmethod()
obj = Inheritance()
obj.method("arya")
print(obj.king)
obj.king = "shourya"
print(obj.king)
obj.king = 20
print(obj.king)
obj.king = "pythan is dynamic typed and just refer to the objects the object has the type not the variable var" \
"variable do not have a fixed type"
print(obj.king)
print(Inheritance.var)
Inheritance.var = "459403kdjf"
print(obj.var)   # no problem static is belong to the class okay if you want to be aceses you should use class



