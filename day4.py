a =[1,23,3,4,5,6]
print(type(a))

data = ['arnav', 'sahil', 'pratik', 'satyarth']
print(data)
print(len(data))
print(data[0])
print(data[-1])
#print(data[3]) =>index out of range error

data = ['arnav', 'sahil', 'pratik', 'satyarth']
print(data[0:3]) 
print(data[:3])
print(data[1:])
print(data[:])


#method for adding items in list
#append
#insert
#extend
#concat

data = [1,2,3,4,5]
data.append("hello")
print(data)

data =[]
data.append(1)
data.append(2)
print(data)

# insert
data = [1,2,3,4,5]
data.insert(1,1.5)
print(data)
data.insert(100,500)
print(data)

# extend
a =[1,2,3,4,5]
b = [6,7,8,9,10]
b.extend(a)
print(a)
print(b)


# concat (+)
a =[1,2,3,4,5]
b = [6,7,8,9,10]
print(b+a)
print(a,b)

data = [1,2,3,4,5]
del data[0]
print(data)

