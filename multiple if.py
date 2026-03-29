height=int(input('Enter your height in feet: '))
bill=0
if height>3:
    age=int(input('Enter your age: '))
    if age<12:
        bill=150
        print('Your ticket is 150rs')
    elif age<18:
        bill=250
        print('Your ticket is 250rs')
    else :
        bill=500
        print('Your ticket is 500rs')
    want_photo=input('Do you want to take photo:(Y/N) ')
    if want_photo=='y' or want_photo=='Y':
        bill=bill+50
    print(f'Your total bill is: {bill}')
else:
    print("can't ride")