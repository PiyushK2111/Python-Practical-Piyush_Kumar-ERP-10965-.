# Piyush_Kumar_10965_Unit:1_1.1

while True:
    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome Check")
    print("3. GCD and LCM Calculation")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")
    choice=input("Enter your choice: ")

    # Type casting and validation
    try:
        choice=int(choice)
    except ValueError:
        print("Invalid input! Enter a number.")
        continue
    if choice==1:
        n=int(input("Enter a number: "))
        if n<=0:
            print("Enter a positive number.")
            continue
    
        # Prime Check
        count=0
        for i in range(1,n+1):
            if n%i==0:
                count+=1
        if count==2:
            print(n,"is a Prime Number.")
        else:
            print(n,"is not a Prime Number.")

        # Prime Factors
        print("Prime Factors:")
        i=2
        while n>1:
            if n%i==0:
                print(i,end=" ")
                n=n//i
            else:
                i+=1
        print()
    elif choice==2:
        n=int(input("Enter a number: "))
        if n<0:
            print("Enter a non-negative number.")
            continue

        # Armstrong Check
        temp=n
        digits=len(str(n))
        total=0
        while temp>0:
            digit=temp%10
            total=total+digit**digits
            temp=temp//10
        if total==n:
            print(n,"is an Armstrong Number.")
        else:
            print(n,"is not an Armstrong Number.")

        # Palindrome Check
        temp=n
        reverse=0
        while temp>0:
            digit=temp%10
            reverse=reverse*10+digit
            temp=temp//10
        if reverse==n:
            print(n,"is a Palindrome.")
        else:
            print(n,"is not a Palindrome.")
    elif choice==3:
        a=int(input("Enter first number: "))
        b=int(input("Enter second number: "))

        # GCD Calculation
        x=abs(a)
        y=abs(b)
        while y!=0:
            remainder=x%y
            x=y
            y=remainder
        gcd=x

        # LCM Calculation
        if a==0 or b==0:
            lcm=0
        else:
            lcm=abs(a*b)//gcd
        print("GCD =",gcd)
        print("LCM =",lcm)
    elif choice==4:
        rows=int(input("Enter number of rows: "))
        if rows<=0:
            print("Enter a positive number.")
            continue

        # Numeric Pyramid
        for i in range(1,rows+1):
            for j in range(rows-i):
                print(" ",end=" ")
            for j in range(1,i+1):
                print(j, end=" ")
            print()
    elif choice==5:
        pass
    elif choice==6:
        print("Program Exited Successfully!")
        break
    else:
        print("Invalid choice! Try again.")
        continue