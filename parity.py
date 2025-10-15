def main():
    n = int(input("What's the number? "))
    if is_even(n):
        print("Even")
    else:
        print("Odd")

def is_even(n):
    return n%2==0

main()