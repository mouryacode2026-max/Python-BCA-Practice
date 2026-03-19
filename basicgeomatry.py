# area and perimeter of square
def method(length,breadth):
    perimeter = 2*(length*breadth)
    return perimeter


def method2(length,breadth):
    area = length * breadth
    return area

#rectangle area
def method3(length,breadth):
    area = length * breadth
    perimeter =2*(length + breadth)
    print("this is the perimeter of rectangle" ,perimeter,)
    return area





print(method(5,5))
print(method2(5,5))

result = method3(5,8)
print(f"area of rectangle {result} ")

    
