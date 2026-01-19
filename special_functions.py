num1= [1,2,3,4]
num2 = [4,5,6,7]
result = list(map(lambda x,y: x+y, num1,num2))
print("The adddition of the 2 lists: ",result)

num3= [6,8,9,5,10]
def sq(n):
    return n**2

square = list(map(sq,num3))
print("Square of the numbers in the list: ",square)