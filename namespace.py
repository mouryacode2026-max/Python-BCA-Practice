# enclosing namespace 
# def method1():  # inside the function another function by means nested so we call enclosing namespace

#     x = 20  output not coming because this is the rule of enclosing this is valid correct code oaky

#     def method2():
       
#        print(x)  


    # method2()  
 

# 
# 
# 
#  
#     

# learn first namespace scope very important okay 

# h = 88
# def hii():
#     x = 55  # local scope we cannot acesses across any another function okay
#     y = 100
#     print(id(x))
#     print(id(y))
#     print(id(h))


# def bii(x):  # local scope in its own function same variable doesent matter
#     x = 20  # initializing same name of variable garbage collector will destroy
#     x = 40
#     x = 50
#     x += 10
#     print((x))    

# bii(40)
# hii()

# instance namespace and class level namespace
# hii = 44
# class Mourya:

#     count =0
   
#     # class level space
    
#     stat = "mourya this is static variable"
#     def hii(self,propertydetails):
#         self.itsstoredinsidetheobjectokay = propertydetails  # property details is a temperorary variable it belong to parameter when stack called
#         # it will erase automatically self.itsstored this stored inside the object that means in heap

#     def hey(self,m):
#        print(hii)
#        print(self.stat)
      
#        m +=1
#        i = 20
#        print(i)
#        self.i = m  # instance level space
#        print(m)
#        print(self.itsstoredinsidetheobjectokay)

#     def iiii(age):
#         print(age)
#         print("yes without object we directly called from the class") 

#     @classmethod
   
#     def int_counter(cls):  # doesent need any objects handle by own no objects required
#         cls.count += 1
#         print(cls.count)


#     def justfun():
#         print("just fun") 

         



# obj = Mourya()
# obj.hii("hii")
# obj.hey(550)
# print(obj.i)
# Mourya.justfun()
# print(Mourya.iiii(200))

# # calling class method like this int counter

# Mourya.int_counter()
# print(Mourya.count)

           
#local namespace 

# class M:

#     @staticmethod
#     def hii():
#         print("iam static decorator i do not associated with objects and self and cls")
    
#     def localmethod(self):
#        self.Name = 55
#        print(self.Name)
#        Name = "arya"
#        age = 20
#        decimal = 5.0
#        print(Name)

#        print(Name + Name)
#        #print(Name + age)  # we cannot add string to int because of python is type safe language
#        print(age + decimal)
#        print(Name)

# obj = M()  
# M.hii() # static also possible without any objects we can call directly okay by using class name
# M.localmethod() # we cannot acesss instance method by using classname we must create the object okay not possible
# #M.localmethod()  # with \out @classmethod decorator we can call method by using classname but instance method we cannot call its not acessible okay
# #print(M.Name)  # without @classmethoddecorator we cannot call by attribute attributes is nothing but stored data inside it
# age = 2
# print(age)
# #print(obj.Name)  

