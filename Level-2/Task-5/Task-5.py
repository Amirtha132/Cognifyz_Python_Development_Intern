import os
file_path=os.path.join(os.path.dirname(__file__),"sample.txt")
file=open(file_path,"r")
text = file.read().lower()
file.close()

words = text.split()

count = {}

for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1

print("Word Count:")

for word in sorted(count):
    print(word, ":", count[word])