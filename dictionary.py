var = {'mourya':'bca','arya':'iti','shourya':'puc'} # unordered structure mutable in dictionary concate not possible
var2 = {'iashwarys':20,'gagan': 24}
var.update(var2)
del var['mourya']
print(var)
print(var.keys())
print(var.values())
print(var.items())
print(len(var))
var ['ramesh'] = 'farmer' # we can insert new one because mutable
print(var)

print(var.get('gagan'))
print(var.clear())
print(var)
# imutable
tup = (1,22,3,33,44,'mouty')
#print(max(tup))
#print(min(tup))
print(tup.count(1))
# sum is not countable because in tuple there is string also there okay
print(tup)
print(tup)
tup2 = (4,5)
print(tup2[1])
# tup2[3] = 'mourya' # its immutable we cannot do the insert new elemnet here okay
tup = tup + tup2 # concate possible
print(tup)

# type conversion of list and tuple and set dic 
l =[3,4,5,6,4]
k = tuple(l)
# h = dict(k) # dictionary not convertable because of dict is ordered sequence okay
print(k)
print(type(k))
# print(h)
# print(type(h))