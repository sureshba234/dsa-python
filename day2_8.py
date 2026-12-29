def char_count(s):
    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1
    return count

def is_anagram(s, t):
    return char_count(s) == char_count(t)

print(is_anagram("listen", "silent"))   # True
print(is_anagram("rat", "car"))         # False