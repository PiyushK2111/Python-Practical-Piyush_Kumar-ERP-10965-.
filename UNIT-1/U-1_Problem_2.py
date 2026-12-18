# Piyush_Kumar_10965_Unit:1_1.2

text=input("Enter a paragraph: ")
password=input("Enter candidate password: ")

# 1. Word and Sentence Count
words=text.split()
sentences=text.count('.')+text.count('?')+text.count('!')
print("\n===== TEXT FORENSICS REPORT =====")
print("Word Count:",len(words))
print("Sentence Count:",sentences)

# 2. Character Breakdown
upper=0
lower=0
digits=0
special=0
spaces=0
for ch in text:
    if ch.isupper():
        upper+=1
    elif ch.islower():
        lower+=1
    elif ch.isdigit():
        digits+=1
    elif ch.isspace():
        spaces+=1
    else:
        special+=1
print("\n===== CHARACTER BREAKDOWN =====")
print("Uppercase:",upper)
print("Lowercase:",lower)
print("Digits:",digits)
print("Special Symbols:",special)
print("Spaces:",spaces)

# 3. Palindrome Words and Reversed Words
print("\n===== WORD ANALYSIS =====")
for word in words:
    clean=word.strip(".,!?;:")
    if clean.lower()==clean[::-1].lower():
        print("Palindrome Word:",clean)
    print("Reversed Word:",clean[::-1])

# 4. Masked Preview
print("\n===== MASKED PREVIEW =====")
masked=""
for ch in text:
    if ch.isdigit():
        masked+="*"
    else:
        masked+=ch
print(masked)

# 5. Password Policy Auditor
print("\n===== PASSWORD AUDIT =====")
length=len(password)
has_upper=False
has_lower=False
has_digit=False
has_special=False
has_no_space=True
for ch in password:
    if ch.isupper():
        has_upper=True
    elif ch.islower():
        has_lower=True
    elif ch.isdigit():
        has_digit=True
    elif ch.isspace():
        has_no_space=False
    else:
        has_special=True
score=0

# Checking 5 security rules
if length>=10:
    print("Length >= 10: Passed")
    score+=1
else:
    print("Length >= 10: Failed")
if has_upper and has_lower:
    print("Mixed Case: Passed")
    score+=1
else:
    print("Mixed Case: Failed")
if has_digit:
    print("Contains Digit: Passed")
    score+=1
else:
    print("Contains Digit: Failed")
if has_special:
    print("Contains Special Symbol: Passed")
    score+=1
else:
    print("Contains Special Symbol: Failed")
if has_no_space:
    print("No Spaces: Passed")
    score+=1
else:
    print("No Spaces: Failed")
print("\nPassword Strength:",score,"/ 5")
if score==5:
    print("Strong Password")
elif score>=3:
    print("Medium Password")
else:
    print("Weak Password")