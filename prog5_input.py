#what happens with these ?
x= input ("enter a number: ")
print (int(x))
print (float(x))

#get user's name
name = input("Enter your name: ")
print ("Hello,",name)

#get multiple inputs
first = input("first name: ")
last = input("last Name: ")

#combine with concatenation
full_name = first + " " + last
print ("Full Name: " ,full_name)

#using f-strings
print (f"Hello {first} {last}")

#demonstrate type issue
age = input("Enter your Age: ")
print(f"Type of age :{type(age)}")

#convert for math
age_num = int(age)
next_year = age_num + 1
print(f"Next year you will be : {next_year}")