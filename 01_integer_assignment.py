# INTEGER DATATYPE ASSIGNMENT
# ===========================
import math as m
# SOLVED EXAMPLE
# --------------
# Question: Calculate the sum of first 5 even numbers
print("SOLVED EXAMPLE:")
print("Calculate the sum of first 5 even numbers")
first_5_even = [2, 4, 6, 8, 10]
sum_even = sum(first_5_even)
print(f"First 5 even numbers: {first_5_even}")
print(f"Sum: {sum_even}")
print("-" * 50)

# ASSIGNMENT QUESTIONS
# ===================

# Question 1: Calculate the product of first 10 natural numbers
print("Question 1: Calculate the product of first 10 natural numbers")
# Your code here
x=range(1,10)
product=1
for i in x:
    product=i*product
print(product)


# Question 2: Find the remainder when 156 is divided by 7
print("\nQuestion 2: Find the remainder when 156 is divided by 7")
# Your code here
remainder=156%7
print(remainder)

# Question 3: Calculate the square of 25
print("\nQuestion 3: Calculate the square of 25")
# Your code here
ans=25**2
print(ans)

# Question 4: Find the cube root of 125
print("\nQuestion 4: Find the cube root of 125")
# Your code here
ans1=125**(1/3)
print(ans1)

# Question 5: Calculate the sum of digits in number 12345
print("\nQuestion 5: Calculate the sum of digits in number 12345")
# Your code here
n=12345
sum1=0
while n>0:
    rem=n%10
    sum1=sum1+rem
    n=n//10
print(sum1)

# Question 6: Check if 97 is a prime number
print("\nQuestion 6: Check if 97 is a prime number")
# Your code here
A=97
flag=0
i=2
while i<=m.sqrt(A):
    if(A%i==0):
        flag=1
        break
    i+=1
if(flag==1):
    print("not a prime")
else:
    print("prime")
        

# Question 7: Find the factorial of 8
print("\nQuestion 7: Find the factorial of 8")
# Your code here
b=8
fac=1
i=1
while(i<=b):
    fac=fac*i
    i+=1

print(fac)
# Question 8: Calculate the average of numbers: 15, 23, 31, 42, 56
print("\nQuestion 8: Calculate the average of numbers: 15, 23, 31, 42, 56")
# Your code here
S=15+23+31+42+56
avg=S/5
print(avg)

# Question 9: Find the greatest common divisor (GCD) of 48 and 36
print("\nQuestion 9: Find the greatest common divisor (GCD) of 48 and 36")
# Your code here
a1=48
b1=36
while b1 !=0:
    a1,b1=b1, a1%b1
print(a1)

# Question 10: Calculate the sum of first 20 odd numbers
print("\nQuestion 10: Calculate the sum of first 20 odd numbers")
# Your code here 
l=range(1,20,2)
D=0
for i in l:
    D=D+i
print(D)
    