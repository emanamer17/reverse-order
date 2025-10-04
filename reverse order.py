def count_digits(number):
    digits = len(str(abs(number)))  
    print("Number of digits:", digits)
num = int(input("Enter a number: "))
count_digits(num)
