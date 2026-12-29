count = {}
for ch in "apple":
    count[ch] = count.get(ch,0)+1
print(count)