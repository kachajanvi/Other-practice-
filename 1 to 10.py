#(1)if statement
age = 28
if age >= 18:
    print("eligible to vote")

#(2)if-else statement
num = 10
if num % 2 == 0:
    print("even")
else:
    print("odd")

#(3)if-elif-else ladder
marks = 75

if marks >= 90:
    print("A")
elif marks >= 70:
    print("B")
else:
    ptint("C")

#(4)nested if statement
age = 20
has_id = True

if age >= 18:
    if has_id:
        print("entry allowed")
    else:
        print("ID required")
else:
    print("underage")

#(5)match-case statement
day = 1

match day:
    case 1:
        print("monday")
    case 2:
        print("tuesday")

#(6)while loop
i = 1

while i <= 5:
    print(i)
    i += 1

#(7)for loop
for i in range(1,8):
    print(i)

#(8)range()function
for i in range(5):
    print(i)

#(9)break statement
for i in range(1,10):
    if i == 5:
        break
    print(i)

#(10)continue statement
for i in range(1,7):
    if i == 3:
        continue
    print(i)
