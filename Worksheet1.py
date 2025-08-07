#  Q1
print("Twinkle Twinkle little star \n How I wonder what you are!")
print("Up above the world so high, \n Like a diamond in the sky")
print("Twinkle Twinkle little star \n How I wonder what you are!")

# Q2
A=input("Enter your first name:")
B=input("Enter your second name:")
print("Reversed",B + " " + A)

#Q3
radius=float(input("Enter the radius of the circle:"))
area=3.14*radius*radius
print("Area of the circle is:", area)

# Q4.
color_list = ["Red", "Green", "White" , "Black"]
print("First color:", color_list[0])
print("Last color:", color_list[-1])

# Q5
n=input("Enter a number:")
result=int(n)+int(n*2)+int(n*3)
print("Result:", result)

# Q6.
data=input("Enter comma separated numbers:")
num_list= data.split(",")
num_tuple=tuple(num_list)
print("List:", num_list)
print("Tuple:", num_tuple)

# Q7.
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
print("Before swapping: a=", a, "b =", b)
a, b= b, a
print("After swapping: a=", a ,"b =",b)

#Q8
num=int(input("Enter a number:"))
if num % 2 == 0;
    print("Even")
    else;
    print("Odd")

# Q9.
n=int(input("Enter a number:"))
fact=1
for i in range(1, n+1):
    fact *= i
    print("Factorial of", n, "is", fact)

# Q10.
num=int(input("Enter a number:"))
if num > 1:
    for i in range(2, num):
        if (num % i)==0:
            print(num, "is not a prime number")
            break
        else:
  s          print(num, "is a prime number")

 # Q11.
 x1=float(input("Enter x1:"))
 y1=float(input("Enter y1:"))
 x2=float(input("Enter x2:"))
 y2=float(input("Enter y2:"))
 distance=((x2-x1)**2 + (y2-y1)**2)
 print("Distance between points (", x1, ")")

#Q12.
angle1=float(input("Enter first angle:"))
angle2=float(input("Enter second angle:"))
angle3=float(input("Enter third angle ")) 
if angle1>0 and angle2>0 and angle3>0 and (angle1+angle2+angle3)==180:
    print("Valid triangle")
else:
    print("Invalid Triangle")

#Q13.
P=float(input("Enter principal amount:"))
R=float(input("Enter rate of interest:"))
T=float(input("Enter time in years:"))
CI=P*(1+R/100)**T
print("Compound Interest is:", CI)

#Q14.
n=int(input("Enter a number:"))
if n<2:
    print("It is not a prime number")
else:
    for i in range(2, int(n**0.5)+1):
        if n%1==0:
            print(n, "is not a prime number")
            break
        else:
            print(n, "is a prime number")

#Q15.
N = int(input("Enter a positive integer N: "))
sum_of_squares = 0
for i in range(1, N + 1):
    sum_of_squares += i ** 2
print("The sum of squares from 1 to", N, "is:", sum_of_squares)

