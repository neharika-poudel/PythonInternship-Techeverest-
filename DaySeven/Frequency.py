# Take input from user
text = input("Enter a sentence: ").lower()
# Split the sentence into words
words = text.split()

count = {}

for word in words:
    if word in count:
        count[word] += 1     
    else:
        count[word] = 1      

print("\nWord Frequency:")
for word in count:
    print(word, ":", count[word])

