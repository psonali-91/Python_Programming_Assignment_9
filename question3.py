# write a program which accepts one number and prints square of that number
def multi(no1):
    result = 0
    result = no1 * no1
    return result


def main():
    no1 = int(input("Enter a number :"))
    ans = multi(no1)

    print(f"square of {no1} is :", ans)


if __name__ == "__main__":
    main()



"""
Response:
Enter a number :5
square of 5 is : 25
"""