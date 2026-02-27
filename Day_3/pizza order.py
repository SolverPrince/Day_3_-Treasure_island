print("Welcome to the python PIZZA shop".title())
size=input("Which size do you preffer small $10, medium $15, large $20".title().lower())
cheeze=input("Do you want extra cheeze: Small/Medium $2 and large $3".lower())
peprori=input("Do you want  peproni over it: Small/Medium $2 and large $3".lower())

bill=0

if size=="small":
    bill+=10
    if cheeze=="yes":
        bill+=2
    if peprori=="yes":
        bill+=2

if size == "medium":
    bill += 15
    if cheeze == "yes":
        bill += 2
    if peprori == "yes":
        bill += 2

if size == "large":
    bill += 20
    if cheeze == "yes":
        bill += 2
    if peprori == "yes":
        bill += 2

print(bill)