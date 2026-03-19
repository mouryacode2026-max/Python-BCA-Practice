# exception handling
# try:
#   #  number = int(input("Enter two numbers"))
#    # print(1/number)
  
#    num1 = 1
#    num2 = 0
#    print(num1/num2)

  

# except ZeroDivisionError:
#     print("invalid number please user try any othername")

# except ValueError:
#     print("please enter valid int do not enter any string")  # any string enter that case happen

# except Exception:
#     print("something went wrong")    

# finally:
#     print("always excuted if the exception or regardless but finally always excuted")       


# in pythan operator overloading inbuilt nahi we should create object and later we create

class _opeRaTor:
    def __init__(self,num1,num2):
        self.num1 = num1
        self.num2 = num2  #python is case sensitive okay

    def __add__(self,other):
        return (self.num1 + self.num2 ) + (other.num1 + other.num2)
    
obj = _opeRaTor(2,10)
obj1 = _opeRaTor(4,5)    

print(obj + obj1)