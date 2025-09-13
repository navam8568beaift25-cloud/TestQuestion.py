# # Write a python programme to check whether two numbers are equal using comparison operator

# n1 = int(input("enter the no. 1 :"))
# n2 = int(input("enter the no. 2:" ))
# if n1==n2:
#     print("The numbers are equal")
# else:
#     print("The numbers are not equal")

# # write a programme to check whether a programme lies b/w 10 and 50 using logical operator

# number = int(input("enter the no. :"))
# if number>=10 and number<50:
#     print("The number lies b/w 10 and 50")
# else:
#     print("The number doesn't lies b/w 10 and 50 ")  

# Write a programme to demonstrate bitwise operation on two numbers

# a = int(input("enter the no. 1 :"))
# b = int(input("enter the no. 2 :"))
# print("a & b =",a&b)
# print("a|b = ",a|b)
# print("a^b =",a^b)
# print("a<<b",a<<b)
# print("a>>b",a>>b)

# Take two no. and their arthmetic

# a = int(input("enter the no. 1 :"))
# b = int(input("enter the no. 2 :"))
# sum  = a +b
# print(sum)
# difference = a - b
# print(difference)
# product = a*b
# print(product)
# division = a/b
# print(division)

# a= int(input("enter the number"))
# b= int(input("enter the number"))
# rd = a+b
# a=rd-a
# b=rd-b
# print("a is:",a)
# print("b is:",b)

# perform arthmetiv operation\

# a = int(input("enter the number 1:"))
# b = int(input("enter the number 2:"))

# c = a+b
# print(c)

# d=a-b
# print(d)

# e=a*b
# print(e)

# f=a/b
# print(f)

# Name and age as input

# a = input("enter the name :")
# b = input("enter the age :")
# def greet (a,b):
#     print(f"my name is {a}and i am {b} year old")
# greet(a,b)

# even and odd

# num = int(input("enter the number:"))
# if num %2 ==0:
#     print("num is even")
# else:
#     print("num is odd")

# membership of an element in list
# rex = [1,3,5,7,9,11]
# n= int(input("enter the no. 1 :"))
# if n in rex:
#     print("n is present in rex")
# else:
#     print("n is not present in rex")

# if n not in rex:
#     print("n is not present in rex")
# else:
#     print("n is definetly present in rex")

# print no from 1 to 20 by for loop

# for i in range(1,21,1):
#     print(i)


# multiplication table
# for i in range(10):
#     if (i==10):
#         print("skip the titeration")
#         continue
#     print("5 X",i+1,"=",5*(i+1))


# # no. present by for-else
# numbers = [10,20,30,40,50]
# target = int(input("enter the number :"))
# for num in numbers:
#     if num==target:
#         print("no. is present")
# else:
#     print("no is not present")

# print no from 1 to 10 but skip 5 using continue
# for i in range(1,11,1):
#     if (i==5):
#         print("skip the titeration")
#         continue
#     print(i)


# # print no from 1 to 10 but breaks at 7
# for i in range(1,11,1):
#     if i == 7:
#         break
#     print(i)


# Print hello 5 times but does nothing when loop counter is 3
# for i in range(1,6):
#     if i==3:
#         pass
#     else:
#         print("hello")

# # write a programme to create an illeteratr for a list and print all elements using next()
# my_list = [10,20,30,40,50]
# my_illeterator = iter(my_list)
# print(next(my_illeterator))
# print(next(my_illeterator))
# print(next(my_illeterator))
# print(next(my_illeterator))
# print(next(my_illeterator))

# Write a program to generate sq. of numbers using a for loop with an iterator
# numbers = [1,2,3,4,5]
# num_iterator = iter(numbers)
# for num in num_iterator:
#     square = num**2
#     print("square of {num} is {square}")

# take int,float and string inout from user and print them using f-string
# int_input = int(input("enter the number :"))
# float_input = float(input("enter a float :"))
# string_input  = input("enter a string :")
# print(f"you entered integer : {int_input}, float :{float_input}, and string: {string_input}")

# Write a program to check the type of variable integer ,float,string,list,tuple and dictionary
# a= 10
# b= 10.5
# c = "hello"
# d = [1,2]
# e = (1,2)
# f ={"k":"f","j":"r"}
# print(type(a))
# print(type(b))
# print(type(c))
# print(type(d))
# print(type(e))
# print(type(f))

# celcius t0 farenhite
# celcius = float(input("enter temp."))
# def celcius_to_fahrenheit(celcius):
#     return(celcius * 9/5) + 32
#     print(celcius_to_fahrenheit)

# check whether a programme is mutable or immutable by using modification
# ?

# membership of an element in list using in and not in
# membership of an element in list
# rex = [1,3,5,7,9,11]
# n= int(input("enter the no. 1 :"))
# if n in rex:
#     print("n is present in rex")
# else:
#     print("n is not present in rex")

# if n not in rex:
#     print("n is not present in rex")
# else:
#     print("n is definetly present in rex")

# write a programme to check whether a no is positive negative or zero
# n = int(input("enter the number :"))
# if n>0:
#     print("no. is positive")
# elif n==0:
#     print("no. is zero")
# else:
#     print("no. is negative")

# enter three no. and find the largest
# a = int(input("enter first no."))
# b = int(input("enter second no."))
# c = int(input("enter third no."))
# if a>=b:
#     if a >=c:
#         largest = a
#     else:
#         largest = c
# else:
#     if b>= c:
#         largest = b
#     else:
#         largest =c
# print(largest)

