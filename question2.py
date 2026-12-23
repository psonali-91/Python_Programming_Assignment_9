# Write a program which contains one function ChkGreater() that accepts two 
# numbers and print the greater numbers
# Input : 10 20
# Output : 20 is greater


def ChkGreater(no1, no2):
    if no1 > no2:
        print(f"{no1} is greater ")
    elif no2 > no1:
        print(f"{no2} is greater ")
    else:
        print(f"{no1} and {no2} are equal")



def main():
    no1 = int(input("Print first number :"))
    no2 = int(input("Print second number :"))

    ChkGreater(no1, no2)

if __name__ == "__main__":
    main()


"""
Response:

Print first number :10
Print second number :20
20 is greater 
"""