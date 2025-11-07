# a
name = input("a) Enter your name: ")
print("   Length:", len(name))

# b
s1 = input("b) Enter a string to convert to UPPERCASE: ")
print("   Uppercase:", s1.upper())

# c
s2 = input("c) Enter a string to convert to lowercase: ")
print("   Lowercase:", s2.lower())

# d
s3 = input("d) Enter a string to count 'a': ")
print("   Count of 'a':", s3.lower().count("a"))

# e
s4 = input("e) Enter a string: Check if it starts with 'Hello': ")
print("   Starts with 'Hello':", s4.startswith("Hello"))

# f
s5 = input("f) Enter a string: Check if it ends with '.com': ")
print("   Ends with '.com':", s5.endswith(".com"))

# g
s6 = input("g) Enter a sentence to find 'Python': ")
print("   Position:", s6.find("Python"))

# g2
s7 = input("Replace 'Java' with 'Python': ")
print("   Result:", s7.replace("Java", "Python"))

# h
s8 = input("h) Enter a string with spaces: ")
print("   Stripped:", s8.strip())

# i
s9 = input("i) Enter a sentence to Capitalize: ")
print("   Capitalized:", s9.capitalize())

# j
s10 = input("j) Enter a sentence to split: ")
print("   Split:", s10.split())

# k
s11 = input("k) Enter words separated by spaces (join with -): ")
print("   Joined:", "-".join(s11.split()))

# l
s12 = input("l) Enter a string to check isalpha(): ")
print("   isalpha():", s12.isalpha())

# m
s13 = input("m) Enter a string to check isdigit(): ")
print("   isdigit():", s13.isdigit())

# n
s14 = input("n) Enter a string to check isalnum(): ")
print("   isalnum():", s14.isalnum())

# o
s15 = input("o) Enter a string to check islower(): ")
print("   islower():", s15.islower())

# p
s16 = input("p) Enter a string to check isupper(): ")
print("   isupper():", s16.isupper())

# q
s17 = input("q) Enter a string to swapcase: ")
print("   swapcase():", s17.swapcase())

# r
s18 = input("r) Enter a sentence for Title Case: ")
print("   title():", s18.title())

# s
s19 = input("s) Enter a string to check isspace(): ")
print("   isspace():", s19.isspace())

# t
s20 = input("t) Enter a string to count vowels: ")
vowels = "aeiou"
print("   Total vowels:", sum(1 for ch in s20.lower() if ch in vowels))

# u
s21 = input("u) Enter a word to check palindrome: ")
clean = "".join(ch.lower() for ch in s21 if ch.isalnum())
print("   Is palindrome:", clean == reverse_no_slice(clean))

# v
s22 = input("v) Enter a string to remove digits: ")
print("   Without digits:", "".join(ch for ch in s22 if not ch.isdigit()))

# w
s23 = input("w) Enter a sentence to replace spaces with _: ")
print("   Replaced:", s23.replace(" ", "_"))

# x
s24 = input("x) Enter a mixed string to extract numbers: ")
print("   Extracted numbers:", "".join(ch for ch in s24 if ch.isdigit()))

# y
s25 = input("y) Enter a sentence to find Capitalized Words: ")
print("   Capitalized words:", re.findall(r'\b[A-Z][a-zA-Z]*\b', s25))

# z
s26 = input("z) Enter a sentence for letter frequency: ")
letters = [ch.lower() for ch in s26 if ch.isalpha()]
freq = Counter(letters)
for ch in sorted(freq):
    print(f"   {ch}: {freq[ch]}")

# aa
s27 = input("aa) Enter a sentence to remove punctuation: ")
table = str.maketrans("", "", string.punctuation)
print("   Without punctuation:", s27.translate(table))

# bb
email = input("bb) Enter email to check '@gmail.com': ")
print("   Valid Gmail:", email.endswith("@gmail.com"))

# cc
s28 = input("cc) Enter a string to reverse (no slicing): ")
print("   Reversed:", reverse_no_slice(s28))
