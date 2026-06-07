if (6!=5):
    print("if is false conditon")
else :
    print("this is true condition")

marks = 85
if (marks >= 80):
    print("Distinction")
    if marks ==80: 
        print("lucky")
    
elif (marks ==100):
    print ("Topper")

elif (marks >= 50 and marks<60):
    if (1==1):
        print("this is true")
    print ("first division")

elif(marks>50 and marks<80):
    print("2nd division")

else:
    print("fail")








purchase = 100
is_member = True
is_coupon = True
if (purchase >= 100 and is_member and is_coupon):
    print("you get 20% discount")
elif is_coupon:
    print("you get 10% discount")
    if (is_member == False):
        print()



gender = "Male"
data = "Male" if gender == "M" else "Female"
print(data)
        
a = 10
b = 1
print(a)

data = "BRoadway"
print(data.upper())
print(data.title())
print(data.lower())

data = "1234"
print(data.isdigit())

data = "abcde"
print(data.isalpha())


        


        