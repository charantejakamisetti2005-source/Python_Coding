size=input("Enter which size of pizza you want(S/M/L)")
bill=0
if size=='S' or size=='s':
    bill+=100
    print("Small Pizza price is 100rs")
elif size=='M' or size=='m':
    bill+=200
    print("Medium Pizza price is 200rs")
else:
    bill+=300
    print("Large Pizza price is 300rs")
add_pepperoni=input("do you want pepperoni(Y/N)?")
if add_pepperoni=='Y' or add_pepperoni=='y':
    if size=='s' or size=='S':
        bill+=30
    else:
        bill+=50
extra_cheese=input("do you wnat extra cheese(Y/N)?")
if extra_cheese=='Y' or extra_cheese=='y':
    bill+=20
print(f'Your total bill is {bill}')