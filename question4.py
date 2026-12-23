# write a program which accepts one number and prints cube of that number


def multi(no1):
    result = 0
    result = no1 * no1 * no1
    return result


def main():
    no1 = int(input("Enter a number :"))
    ans = multi(no1)

    print(f"Cube of {no1} is :", ans)


if __name__ == "__main__":
    main()


"""
Response:

Enter a number :12
Cube of 12 is : 1728
"""