sentence = "Hi i am suresh hello"
count = 0
for ch in sentence.lower().replace(" ",""):
    if ch in "aeiou":
        count += 1
print(count)