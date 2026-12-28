def prime_number(n):
    if n < 2 :
        return False
    for x in range(2,int(n**0.5)+1):
        if n % x == 0:
            return False

    return True
n = int(input("Enter a number:"))
print(prime_number(n))