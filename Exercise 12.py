import random
names=input("Enter everybody's names seperated by comma:")
names_list=names.split(",")
print(names_list)
#length=len(names_list)
#random_choice=random.randint(0,length-1)
#print(f"{names_list[random_choice]} will pay the bill")
#person_selected=random.choice(names_list)
print(f"{random.choice(names_list)} will pay the bill")