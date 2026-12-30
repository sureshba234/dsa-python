def longest_one(s):
    last,best,start = {},0,0
    for i , c in enumerate(s):
        if c in last and last[c] >= start:
            start = last[c]+1
        last[c] = i
        best = max(best, i - start +1)

    return best

f = longest_one("abcabcbb")
print(f)

