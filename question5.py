# Write a program which accepts a one number and checks whether it is divisible by 3 and 5



def divisible(no1):
    if no1 % 3 == 0 and no1 % 5 == 0:
        print(f"{no1} is divisible by 3 and 5")
    elif no1 % 3 == 0 and no1 % 5 > 0:
        print(f"{no1} is divisible by 3 and not by 5")
    elif no1 % 3 > 0 and no1 % 5 == 0:
        print(f"{no1} is divisible 5 and not by 3")
    else:
        print(f"{no1} it is not divisible by 3 and 5")




def main():
    no1 = int(input("Enter a number :"))
    divisible(no1)


if __name__ == "__main__":
    main()



"""
Resposne:

Enter a number :15
15 is divisible by 3 and 5

Enter a number :35
35 is divisible 5 and not by 3

Enter a number :7
7 it is not divisible by 3 and 5

Enter a number :18
18 is divisible by 3 and not by 5
"""