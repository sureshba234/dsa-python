def reverse_1(s):
    return s[::-1]

def palindrome(s):
    l,r = 0 , len(s)-1
    while l < r :
        if not s[l].isalnum():
            l += 1
        elif not s[r].isalnum():
            r -= 1
        elif s[l] != s[r]:
            return False

        else:
            l, r = l+1,r-1

    return True

d=reverse_1("madam")
f=palindrome("suresh")
print(d)
print(f)