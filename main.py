import random

computer = random.choice ([-1,0,1])
youstr = input("Enter Your Choice:")
youDict = {"S": 1, "W":-1, "G": 0}
reverseDict = {1:"Snake", -1:"Water", 0:"Gun"}

you = youDict[youstr]

print(f"You Chose {reverseDict[you]} \n Computer Chose {reverseDict[computer]}")

if (computer == you):
    print ("its a draw")
else:
    if (computer ==1 and you ==-1):  #SANKE VS WATER
        print ("you lose ! ")

    if (computer ==1 and you ==0):  #SNAKE VS GUN 
        print ("you WIN ! ")

    elif (computer ==0 and you ==-1):  #GUN VS WATER 
        print ("you WIN ! ")

    elif (computer ==0 and you ==1):  #GUN VS SNAKE
        print ("you lose ! ")

    elif (computer ==-1 and you ==1): #WATER VS SNAKE
        print ("you WIN ! ")

    elif (computer ==-1 and you ==0): #WATER VS GUN
        print ("you lose ! ")

    else:
        print ("Someting went wrong ! ")
