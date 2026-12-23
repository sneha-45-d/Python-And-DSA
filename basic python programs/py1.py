# To print your name!
x=input("enter your name ")
print("My name is",x)
# # Taking number as input and printing it
num=int(input("enter a number "))
print(num)
# # Adding two numbers 
num1=int(input("enter the first number "))
num2=int(input("enter the second number "))
sum=num1+num2
print(sum)
# #subtracting two numbers 
p=int(input("Enter the first number"))
q=int(input("Enter the second number"))
difference=p-q
print(difference)
# #multiplying two numbers
a=int(input("enter first number "))
b=int(input("enter second number "))
m=a*b
print(m)
# finding quotient of two numbers 
numx=int(input("enter the dividend "))
numy=int(input("enter the divisor "))
quotient=numx/numy
print(quotient)
# # printing remainder of two numbers 
num1=int(input("enter the first number "))
num2=int(input("enter the second number "))
remainder=num1%num2
print(remainder)
#calculating square and cube  of a number 
num=int(input("enter a number "))
square=num*num
print(square)
cube=num*num*num
print(cube)
#calculating average of two numbers 
a=int(input("enter the first number"))
b=int(input("enter the second  number"))
c=(a+b)/2
print(c)
#area of sqaure
side=int(input("enter the side of a square"))
aos=side*side
print(aos)
# area of rectangle
l=int(input("enter the length of rectangle"))
b=int(input("enter the breadth of rectangle"))
area=l*b
print(area)
# area of circle 
r=float(input("enter the value of radious"))
area=3.14*r*r
print(area)
#swap two numbers using third variable
num1=int(input("enter the first number "))
num2=int(input("enter the second number "))
num3=num1
num1=num2 
num2=num3
print(num1,num2)
# swap without using third variable 
a=int(input("enter a first number "))
b=int(input("enter a second  number "))
a=a+b
b=a-b
a=a-b
print(a,b)
#Celcius to faranheit 
celcius=float(input("enter the temp in celcius"))
faranheit= celcius*(9/5)+32
print(faranheit)
#faranheit to celcius 
f= float(input("enter the temp in faranheit"))
celcius=(f-32)*5/9
print(celcius)
# area of traingle 
a=float(input("enter the  first side of traingle"))
b=float(input("enter the second side of traingle"))
c=float(input("enter the third side of traingle"))
area=a*b*c
print(area)
#perimeter of rectangle 
l=float(input("enter the length of rectangle"))
b=float(input("enter the breadth of rectangle"))
perimeter=2*(l+b)
print(perimeter)