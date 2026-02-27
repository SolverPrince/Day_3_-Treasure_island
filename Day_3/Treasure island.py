print("Welcome to the python Treasure island".upper())
ch1=input("Red or black\n")
if ch1=="red":
    ch2=input("walk or run\n")
    if ch2=="walk":
        ch3=input("swim or boat\n")
        if ch3=="swim":
            print("you reached at shore")
        else:
            print("boat collide with mountains")
            print("game over")
    else:
        print("you fall down")
        print("game over")
else:
    print("balck hole")
    print("game over")