def recursive(n):
    if n==0: # this is also base case okay
      return 0
    elif n==1: # base case  or we would say base condition to stop the recursion okay this is base case
        return 1
    else:
        return recursive(n-1)+recursive(n-2)



print("fibnocci value" ,recursive(3))
for n in range(0,10):
       print(recursive(n))



   

   