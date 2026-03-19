# factorial problem

# def factorial(n):
#     result = 1  # but in python we should declare result inside the function because of its python in c++ we declared above the function like global variable
#     # valid but not in python
#     for i in range(1,n+1):
#         result=result*i    # privious digit jote multiply agutte always remember this technique okay
#     return result # return result must be outside the loop if it is not it gives error okay
    
# print(factorial(5))   

# bonus pythonic way
# import math
# print(math.factorial(5))

# we can also do factorial by using recursion that is also taken time complexity O(n)

# even or odd find
# def method(n):
#     for i in range(1,n+1):
      
#        if i % 2 == 0:
#            print("even" , i)
           
#        else:
#            print("odd" , i)




# method(5)   
# 
# # sum of 5 nubers
# 
# def method(n):
#     count=0
#     sum = 0
#     for i in range(n+1):
#         sum+=i
#         count+=1
#     print(sum)   
#     print(count)          

# method(5)


# just maths problem or may be logical we can say okay

# until user ask zero keep adding them okay

# num = int(input("Enter the number:"))
# total = 0
# while num !=0:
#     total += num
#     num = int(input("Enter the next number you want to i will add them"))

# print(total)    
    

# i will make do while in python there is no do while but i simulate to while and if okay

# prime number check until the user enter 1
# while True:
#     num = int(input("enter the number"))
#     if num == 1:  
#       break
#     if num < 2:
#        print("not prime number")
#        continue
#     is_prime = True
#     for i in range(2,num):
#        if num % i == 0:
#           is_prime = False
#           break
#     if is_prime:
#        print("prime number")
#     else:
#        print("this is not a primenumber")    
#   
    