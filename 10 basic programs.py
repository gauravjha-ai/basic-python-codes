#1'''and'''
#2 & 3 
'''

a=int(input("enter the digit 1"))
b=int(input("enter the digit 2"))
sum=a+b
print(f'the sum of two no is',sum)
diff=a-b
print(f'the difference of two no is {diff}')
prd=a*b
print(f'the product of a and b is {prd}')
division=a/b
print(f'the quotient of a and b is {division}')
'''
#4
'''
radius=float(input("enter the radius:"))
area=3.14*radius*radius
print(f'the area of circle is {area}')

circumference=2*3.14*radius
print(f'the circumference of circle is {circumference}')
'''
#5
'''
a=int(input("enter no "))
b=int(input("enter no 2"))
c=(b,a)
print(c)
'''
#another method using third variable 

'''a=int(input("enter the no : "))
b=int(input("enter the no: "))
temp=a
a=b
b=temp
print(a,b)'''

'''a=int(input("enter the no : "))
b=int(input("enter the no: "))
print("before swap :", a,b)
a=a+b
b=a-b
a=a-b

print("after swap: ", a,b)
'''
#temperature conversion celcius to fahrenhit
'''
celsius_temp = float(input("Enter the temperature in Celsius: "))
fahrenheit = (celsius_temp * 9/5) + 32
print(f"The temperature in Fahrenheit is: {fahrenheit:.2f}")
'''
'''total_seconds = int(input("Enter seconds: "))

hours = total_seconds // 3600
remaining = total_seconds % 3600
minutes = remaining // 60
seconds = remaining % 60

print(hours, "hours", minutes, "minutes", seconds, "seconds")
'''

