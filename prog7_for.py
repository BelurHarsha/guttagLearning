#coutn from 0 to 4
for i in range(5):
    print(i)
print("done")

#range with start and end
for i in range(1,6):
    print (i)
print("done")

#range with step
for i in range(0,10,2):
    print(i)
print("done")

#count backwards / countdown
for i in range(5,0,-1):
    print (i)
print("launch")

#sum numbers from 1, 10
total=0
for i in range(1,11):
    total=total+i
print(f"sum of numbers 1 to 10 : {total}")

#print sum of squares of numbers 1-5
for i in range(1,6):
    print(f"{i} squared is {i*i}")

#multiplication table nested loops
for i in range(1,11):
    for j in range(1,11):
        print(f"{i}*{j}={i*j}")
        print()

#even numbers to 10
for i in range(10):
    if i % 2 == 0:
        print(f"{i} is even")
