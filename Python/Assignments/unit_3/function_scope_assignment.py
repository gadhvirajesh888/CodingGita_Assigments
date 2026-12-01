# Function scope assignment 1

# Section A — Predict the Output 

# 1]
def show_number():
    number = 5
    number = number + 1
    print(number)

show_number() #6
show_number() #6

# 2]
number = 100

def show_number():
    number = 50
    print("Inside:", number)

show_number() # Inside : 50
print("Outside:", number)  # Outside : 100

# 3]
college = "ABC College"

def display():
    print("Welcome to", college)

display()  # Welcome to ABC College
print(college)  # ABC College

# 4]
x = 10

def demo():
    print(x)
    x = 20

demo()    # UnboundLocalError

# 5]
x = 10

def demo():
    print(x)
    local_x = 20
    print(local_x)

demo()  #10 #20
print(x) #10

# 6]
score = 15

def update_score():
    global score
    score = score + 5
    print("Inside:", score)

update_score()   # Inside : 20
print("Outside:", score)  # Outside : 20

# 7]
def first():
    value = 10
    print(value)

def second():
    value = 25
    print(value)

first() # 10 
second() #25
first() #10

# 8]
if True:
    message = "Python is easy"

print(message) # Python is easy

# 9]
for number in range(4):
    pass

print(number) # 3

# 10]
number = 100

for number in range(2, 5):
    pass

print(number)  # 4

# 11]
for count in range(0):
    pass

print(count) # NameError

# 12]
count = 1

while count <= 4:
    last_value = count * 2
    count += 1

print(last_value) # 8

# 13]
count = 5

while count < 5:
    result = count * 10

print(result)  # NameError

# 14]
def calculate():
    for number in range(3):
        pass

    print(number)

calculate()  # 2

# 15]
def calculate():
    result = 25
    print(result)

calculate()  # 25
print(result)  # NmaeError

# 16]
def outer():
    number = 40

    def inner():
        print(number)

    inner()

outer() # 40

# 17]
value = 100

def outer():
    value = 50

    def inner():
        value = 20
        print("Inner:", value)

    inner() # Inner : 20
    print("Outer:", value)

outer()  # Outer : 50
print("Global:", value) # Global : 100

# 18]
def outer():
    count = 5

    def inner():
        nonlocal count
        count = count + 3
        print("Inner:", count)

    inner()  # Inner : 8
    print("Outer:", count)

outer()  # Outer : 8
