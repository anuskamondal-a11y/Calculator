#1. Ask the user for their name and age, then print a greeting message.
name=input("Enter your name: ")
age=int((input("Enter your age: ")))
print("Hello",name,"so your age is",age,", it was lovely to meet you !")
#2. Convert temperature from Celsius to Fahrenheit.
c=float(input("Enter the temperature in celcius: "))
f=(c*(9/5)+32)
print("The temperature in fahrenheit is:",f)
#3. Calculate the area of a circle given its radius.
r=int(input("Enter the radius: "))
area=3.14*r**2
print("The area of the circle is: ",area)
#4. Swap two variables without using a third variable.
a=5
b=8
a,b=b,a
print(a,b)
#5. Take a number as input and print its square and cube.
num=int(input("Enter a number: "))
square=num**2
cube=num**3
print("The square of the number is ", square, "and the cube of the number is ",cube)