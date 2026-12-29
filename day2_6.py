sentence = "Hello good morning lets start python practice today"
count = {}
for ch in sentence.lower().replace(" ",""):
    count[ch] = count.get(ch,0) + 1
print(count)