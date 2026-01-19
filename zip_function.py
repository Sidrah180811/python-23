list1= [10,20,30,40]
list2 = [100,200,300,400]

for x,y in zip(list1,list2[::-1]):
    print(x,y)

stocks = ["floral","Vanilla","fruit"]
id = [124,658,980]

dict= {stocks:id for stocks,id in zip(stocks,id)}
print("The dictionary {}".format(dict))