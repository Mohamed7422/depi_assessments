
 
numbers_list = [3, 5, 2, 8, 1, 9, 4]
                
max1 = numbers_list[0]                     
for x in numbers_list[1:]:
    if x > max1:
        max1 = x

print("max:", max1 ) 

#-------------------------------------
def count_vowels(text_string: str) -> int:

    vowels = set("aeiouAEIOU")
    count = 0
    for ch in text_string:
        if ch in vowels:
              count  += 1
    return count

print(count_vowels("Playing Soccer"))  

#-------------------------------------
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

def primes_in_range(a: int, b: int):
    primes = []
    for n in range(a, b + 1):
        if is_prime(n):
            primes.append(n)
    return primes

print(primes_in_range(10, 30))

#-------------------------------------
def fibonacci(n: int):
    seq = []
    a, b = 0, 1
    for i in range(max(0, n)):
        seq.append(a)
        a = b 
        b = a +b
    return seq

print(fibonacci(10))

#-------------------------------------
def withdraw(balance: float, amount: float) -> float:
    if amount <= 0:
        raise ValueError("Amount must be positive.")
    if amount > balance:
        raise ValueError("Insufficient funds.")
    return balance - amount

bal = 1000.0
bal = withdraw(bal, 250.0)
print("new balance:", bal) 

#-------------------------------------
def common_elements(a, b):
    b_set = set(b)    
    seen = set()
    common = []

    for x in a:       
        if x in b_set and x not in seen:
            common.append(x)
            seen.add(x)

    return common

print(common_elements([1,2,3,4,5,6], [3,5,7,9]))  

#-------------------------------------
#Calculating Factorial of a Number
def factorial(n):
    fac = 1
    if n == 0:
        return 1
    elif n<0:
        return 0
    else:
        for i in range(1, n+1):
              fac = fac * i
        print(f"The factorial of {n} is {fac}")
        return fac
#-------------------------------------------
# Fibonacci sequence: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
def fibonacci(n):
    fib_set = [0, 1]
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        for i in range(2, n+1):
            fib_set.append(fib_set(i-1) + fib_set(i-2))
        return fib_set
    

    
         
# Validating User Input with While Loop
def user_input_validation(name, age) :

    while True:
       
            name = input("Enter your full name").strip()
            parts = name.split()
            if len(parts)>=2 and all(p.isalpha() for p in parts):
                break
            print("Invalid name. Please enter first and last name (letters only)")
              
    while True:

        try:
            
            age  = int (input("Enter Your Age (integer)(between 18 and 60):"))
            if 18<=age<=60:
                break
            print("Age must be a positive number and between 18 and 60")
        except ValueError:
            print("Invalid Input please enter a valid age ")      

    return name, age        

#------------------------------
#Finding the Sum of Digits of a Number
def sum_of_digits(number:int) -> int:
    number = abs(number)
    sum = 0
    while number>0:
        digit = number % 10
        sum += digit
        number //= 10
     
    return sum  
#--------------------------------------
# Drawing a Simple Pattern Using Loops
def shap_pyramid(rows):
    for r in range(1, rows+1):
        for c in range(rows - r):
            print(" ", end="") 
        for c in range(2*r - 1):
            print("*",end="")    
        print()    
#--------------------------------------
# Checking for Palindrome Strings
def check_palindrome(text):
    my_str = text.lower()
    reversed_str = my_str[::-1] 

    if my_str == reversed_str:
        return True
    else:
        return False   
    
#another way for palindrom
def check_palindrome_two(text):
    str = text.lower()
    return str == str[::-1]     

#Creating a Dictionary from Two Lists
def create_dict(list1, list2):
    merg_dict = {key: value for key, value in zip(list1, list2)}
    return merg_dict

#Simulating a Simple Password Check
def check_password(password):
    import re
    if len(password)<8:
        return "Weak Password"
    if not re.search("[A-Z]", password):
        return "Weak Password: No Uppercase Found"
    if not re.search("[a-z]", password):
        return "Weak Password: No Lowercase Found"
    if not re.search("[0-9]", password):
        return "Weak Password: No Digits Found"
    if not re.search("[!@#$%^&*]", password):
        return "Weak Password: No Special Characters Found"
    return "Strong Password"

#Generating a Multiplication Table for a Given Number
def multiplication_table(number):
    for i in range(1, 11):
        print(f"{number} x {i} = {number * i}")
 
#--------------------------------------
scores = [50, 62, 95 , 84, 45 ,80 , 72 , 75]
#output: ['F', 'D', 'A', 'B', 'F', 'B', 'C', 'C']   

def calculate_grades(scores):
    grades = ["A" if score >= 90 
              else "B" if score >= 80
              else "C" if score >= 70
              else "D" if score >= 60
              else "F" for score in scores] 

    return grades    

grades =calculate_grades(scores)

print(grades)

#--------------------------------------
y = [[]]
rows_num = 5

for i in range(1, rows_num+1):
    row = ["X" if c==i else "Even" if i%2==0 else "Odd"
           
           for c in y]
    y.append(row)

print(y)    