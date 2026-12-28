def sum_of_digits(n):
    total = 0
    while n > 0 :
        remainder = n % 10
        total = total + remainder
        n = n//10
    return total

n = int(input("enter a number:"))
print(sum_of_digits(n))
