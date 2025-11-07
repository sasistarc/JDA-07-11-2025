text= "i am New to this office but not New to remove dighits in strings"
text=text.lower()
words=text.split()
for word in set(words):
    print(word,"=",words.count(word))
