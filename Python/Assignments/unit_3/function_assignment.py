# Python Functions Assignments

# Function assignment 1


# Section A - Basic Function Practice

# 1]

# def display_welocme():
#     print("================================ \n Welcome to Python Programming \n    Let's learn Functions! \n================================")

# display_welocme()
# display_welocme()
# display_welocme()
    
# 2]

# def display_student_card(name, age, course):
#     print("+--------------------------------+")
#     print("|         STUDENT CARD           |")
#     print("+--------------------------------+")
#     print(f"| Name  : {name}                  |")
#     print(f"| Age   : {age}                     |")
#     print(f"| Course: {course}                 |")
#     print("+--------------------------------+")

# display_student_card("Rahul", 18, "B.Tech")
# display_student_card("Priya", 19, "BCA")
# display_student_card("Aman", 20, "B.Sc")

# 3]

# def calculate_square(number):
#     print("Square: " , number ** 2)

# def calculate_cube(number):
#     print("Cube: " , number ** 3)

# def calculate_double(number):
#     print("Double: " , number *2)

# calculate_square(4)
# calculate_cube(4)
# calculate_double(4)

# 4]

# def calculate_simple_interest(principal, rate, time):
#     si = (principal * rate * time) / 100
#     amount = principal + si

#     print("Principal:", principal)
#     print("Rate:", rate,"%")
#     print("Time:", time, "years")
#     print("Simple Interest:", si)
#     print("Total Amount:", amount)


# calculate_simple_interest(5000, 5, 2)

# 5]

# def check_even_odd(number):
#     if number % 2 == 0:
#         print(number, "is an Even number.")
#     else:
#         print(number, "is an Odd number.")


# check_even_odd(12)
# check_even_odd(7)

# Section B - Parameters, Arguments, and Return Values

# 6]

# def find_largest(number_1, number_2):
#     if number_1 > number_2:
#         return number_1
#     else:
#         return number_2


# result = find_largest(25, 40)
# print("Largest number:", result)

# 7]

# def celsius_to_fahrenheit(celsius):
#     fahrenheit = (9 / 5) * celsius + 32
#     return fahrenheit


# def fahrenheit_to_celsius(fahrenheit):
#     celsius = (5 / 9) * (fahrenheit - 32)
#     return celsius


# fahrenheit = celsius_to_fahrenheit(0)
# print(fahrenheit)

# celsius = fahrenheit_to_celsius(98.6)
# print(celsius)

# 8]

# def calculate_sum_1(a, b):
#     print(a + b)


# def calculate_sum_2(a, b):
#     return a + b


# result_1 = calculate_sum_1(10, 20)
# result_2 = calculate_sum_2(10, 20)

# print("Result from first function:", result_1)
# print("Result from second function:", result_2)


# 1. calculate_sum_2() returns a value.
# 2. The first variable contains None because calculate_sum_1() uses print() instead of return.
# 3. No, print() displays a value but does not return it.

# 9]

# def calculate_result(mark_1, mark_2, mark_3, mark_4, mark_5):
#     total = mark_1 + mark_2 + mark_3 + mark_4 + mark_5
#     percentage = total / 500 * 100

#     return total, percentage


# total, percentage = calculate_result(75, 80, 65, 90, 70)

# print("Total Marks:", total)
# print("Percentage:", percentage,"%")

# 10]

# def rectangle_details(length, breadth):
#     area = length * breadth
#     perimeter = 2 * (length + breadth)

#     return area, perimeter


# area, perimeter = rectangle_details(10, 5)

# print("Area:", area)
# print("Perimeter:", perimeter)

# Section C — Default and Keyword Arguments

# 11]

# def greet_user(name, message="Welcome to Python!"):
#     print("Hello", name + "!")
#     print(message)


# greet_user("Rahul", "Good Morning!")

# print()

# greet_user("Priya")

# print()

# greet_user("Aman", message="Keep Learning!")

# print()

# greet_user("Sam")

# 12]

# def calculate_electricity_bill(units, rate=7):
#     bill = units * rate
#     return bill


# bill_1 = calculate_electricity_bill(100)
# bill_2 = calculate_electricity_bill(100, 8)
# bill_3 = calculate_electricity_bill(rate=6, units=100)

# print("Bill 1:", bill_1)
# print("Bill 2:", bill_2)
# print("Bill 3:", bill_3)

# 13]

# def calculate_salary(basic_salary, bonus=2000, deduction=500):
#     final_salary = basic_salary + bonus - deduction
#     return final_salary


# salary_1 = calculate_salary(25000)
# salary_2 = calculate_salary(25000, 3000)
# salary_3 = calculate_salary(25000, 3000, 1000)

# salary_4 = calculate_salary(basic_salary=25000,deduction=800,bonus=4000)

# print("Salary 1:", salary_1)
# print("Salary 2:", salary_2)
# print("Salary 3:", salary_3)
# print("Salary 4:", salary_4)

# Section D — Applying Functions with Previously Learned Topics

# 14]

# def count_digits(number):
#     count = 0

#     if number == 0:
#         return 1

#     while number > 0:
#         number = number // 10
#         count = count + 1

#     return count


# result = count_digits(4826)
# print("Total digits:", result)

# 15]

# def sum_of_digits(number):
#     total = 0

#     while number > 0:
#         digit = number % 10
#         total = total + digit
#         number = number // 10

#     return total


# result = sum_of_digits(482)
# print("Sum of digits:", result)

# 16]

# def reverse_number(number):
#     reverse = 0

#     while number > 0:
#         digit = number % 10
#         reverse = reverse * 10 + digit
#         number = number // 10

#     return reverse

# result = reverse_number(4826)
# print("Reversed number:", result)

# 17]

# def is_palindrome(number):
#     original = number
#     reverse = 0

#     while number > 0:
#         digit = number % 10
#         reverse = reverse * 10 + digit
#         number = number // 10

#     if original == reverse:
#         return True
#     else:
#         return False


# result = is_palindrome(121)
# print(result)

# 18]

# def is_prime(number):
#     if number <= 1:
#         return False

#     divisor = 2

#     while divisor < number:
#         if number % divisor == 0:
#             return False

#         divisor = divisor + 1

#     return True

# result = is_prime(17)
# print(result)

# 19]

# def display_primes(start, end):
#     count = 0
#     number = start

#     print("Prime numbers:", end=" ")

#     while number <= end:
#         if number > 1:
#             divisor = 2
#             is_prime = True

#             while divisor < number:
#                 if number % divisor == 0:
#                     is_prime = False
#                     break

#                 divisor = divisor + 1

#             if is_prime == True:
#                 print(number, end=" ")
#                 count = count + 1

#         number = number + 1

#     print()

#     print("Total prime numbers:", count)


# display_primes(10, 30)

# 20]

# def display_student_report(name, mark_1, mark_2, mark_3):
#     total = mark_1 + mark_2 + mark_3
#     percentage = (total / 300) * 100

#     if percentage >= 40:
#         result = "PASS"
#     else:
#         result = "FAIL"

#     print("================================")
#     print("         STUDENT REPORT")
#     print("================================")
#     print("Name       :", name)
#     print("Subject 1  :", mark_1)
#     print("Subject 2  :", mark_2)
#     print("Subject 3  :", mark_3)
#     print("--------------------------------")
#     print("Total      :", total, "/ 300")
#     print("Percentage :", round(percentage, 2), "%")
#     print("Result     :", result)
#     print("================================")


# display_student_report("Rahul", 75, 80, 65)

# print()



# Function assignment 2

# Part A — Output Guessing Questions

# Section 1 — Parameters, Arguments, and Basic Return Values

# 1]
# def show_details(name, age):
#     print("Name:", name)
#     print("Age:", age)

# show_details("Riya", 19)
# show_details("Aman", 20)


# 2]
# def calculate_sum(a, b):
#     return a + b

# answer = calculate_sum(12, 8)
# print("Answer:", answer)
# print(calculate_sum(5, 7))


# 3]
# def multiply(a, b):
#     result = a * b
#     return result

# multiply(4, 5)
# print("Function completed")


# 4]
# def square(number):
#     return number * number

# result = square(5)
# final_result = result + 10

# print(result)
# print(final_result)


# 5]
# def calculate(number):
#     return number + 5, number * 2

# first, second = calculate(10)

# print(first)
# print(second)
# print(first + second)

# Section 2 — Returning Values and Reusing Them


# 6]
# def get_price(price, quantity):
#     return price * quantity

# bill_1 = get_price(50, 3)
# bill_2 = get_price(20, 4)

# print("Bill 1:", bill_1)
# print("Bill 2:", bill_2)
# print("Total:", bill_1 + bill_2)


# 7]
# def add(a, b):
#     return a + b

# def double(number):
#     return number * 2

# answer = double(add(5, 3))
# print(answer)


# 8]
# def rectangle(length, breadth):
#     area = length * breadth
#     perimeter = 2 * (length + breadth)
#     return area, perimeter

# a, p = rectangle(6, 4)

# print("Area:", a)
# print("Perimeter:", p)


# 9]
# def get_discount(price):
#     return price * 10 / 100

# discount = get_discount(500)
# final_price = 500 - discount

# print("Discount:", discount)
# print("Final price:", final_price)
# print("Double discount:", discount * 2)


# 10]
# def first_function(number):
#     print(number * 2)

# def second_function(number):
#     return number * 2

# result_1 = first_function(6)
# result_2 = second_function(6)

# print("First result:", result_1)
# print("Second result:", result_2)

# Section 3 — Default Arguments


# 11]
# def greet(name, message="Welcome"):
#     print(message, name)

# greet("Rohan")
# greet("Meera", "Good Morning")


# 12]
# def calculate_bill(units, rate=5):
#     return units * rate

# print(calculate_bill(10))
# print(calculate_bill(10, 8))
# print(calculate_bill(5))


# 13]
# def calculate_salary(basic, bonus=1000, deduction=500):
#     return basic + bonus - deduction

# print(calculate_salary(20000))
# print(calculate_salary(20000, 3000))
# print(calculate_salary(20000, 3000, 1000))


# 14]
# def calculate_total(price, quantity=2):
#     total = price * quantity
#     return total

# amount = calculate_total(150)
# print(amount)

# amount = calculate_total(150, 4)
# print(amount)


# 15]
# def make_message(name, course="Python", institute="ABC College"):
#     return name + " is learning " + course + " at " + institute

# print(make_message("Asha"))
# print(make_message("Kabir", "Java"))
# print(make_message("Neha", "C++", "XYZ Institute"))

# Section 4 — Keyword Arguments


# 16]
# def student(name, age, course):
#     print(name)
#     print(age)
#     print(course)

# student(age=18, course="B.Tech", name="Arjun")


# 17]
# def calculate(a, b, c):
#     return a + b * c

# print(calculate(c=4, a=2, b=3))
# print(calculate(b=5, c=2, a=10))


# 18]
# def calculate_amount(price, quantity, discount):
#     total = price * quantity
#     return total - discount

# amount = calculate_amount(discount=50, quantity=3, price=200)
# print("Payable amount:", amount)

# Section 5 — Combining Positional, Keyword, and Default Arguments


# 19]
# def order(item, quantity=1, price=100):
#     return quantity * price

# print(order("Pen"))
# print(order("Notebook", 3))
# print(order("Bag", 2, 500))


# 20]
# def introduce(name, age, city):
#     print(name, "is", age, "years old and lives in", city)

# introduce("Rahul", city="Ahmedabad", age=19)

# Part B — Find and Correct the Mistakes


# 21]
# def calculate_sum(a, b):
#     return a + b

# num_1 = int(input("Enter first number: "))
# num_2 = int(input("Enter second number: "))

# result = calculate_sum(num_1, num_2)
# print("Sum:", result)


# 22]
# def calculate_total(price, quantity):
#     return price * quantity

# total = calculate_total(50, 4)
# print("Total:", total)


# 23]
# def calculate_square(number):
#     return number * number

# result = calculate_square(6)
# print("Square:", result)


# 24]
# def calculate_price(price, quantity=1):
#     return price * quantity

# print(calculate_price(100))
# print(calculate_price(100, 3))


# 25]
# def calculate_total(price, quantity):
#     return price * quantity

# result = calculate_total(price=80, quantity=5)
# print("Total:", result)


# 26]
# def display_student(name, age, course):
#     print("Name:", name)
#     print("Age:", age)
#     print("Course:", course)

# display_student("Riya", age=19, course="B.Tech")


# 27]
# def calculate_bill(amount, tax=5):
#     tax_amount = amount * tax / 100
#     return amount + tax_amount

# print("Bill:", calculate_bill(1000))


# 28]
# def calculate_final_price(price, discount):
#     discount_amount = price * discount / 100
#     return price - discount_amount

# price = 1000
# discount = 10

# result = calculate_final_price(price, discount)
# print("Final price:", result)


# 29]
# def calculate_delivery(amount, delivery_charge=40):
#     return amount + delivery_charge

# total = calculate_delivery(amount=500, delivery_charge=60)
# print("Final amount:", total)


# 30]
# def calculate_marks(mark_1, mark_2, mark_3):
#     total = mark_1 + mark_2 + mark_3
#     average = total / 3
#     return total, average

# total, average = calculate_marks(70, 80, 90)

# print("Total:", total)
# print("Average:", average)

# Part C — Statement-Based Programming Questions

# Section 1 — Parameters and Return Values


# 31]
# def calculate_bill(price, quantity):
#     return price * quantity

# print("Total Bill:", calculate_bill(50, 3))
# print("Total Bill:", calculate_bill(120, 2))
# print("Total Bill:", calculate_bill(75, 4))


# 32]
# def convert_time(total_minutes):
#     hours = total_minutes // 60
#     minutes = total_minutes % 60
#     return hours, minutes

# hours, minutes = convert_time(135)
# print("Hours:", hours)
# print("Minutes:", minutes)

# hours, minutes = convert_time(60)
# print("Hours:", hours)
# print("Minutes:", minutes)

# hours, minutes = convert_time(245)
# print("Hours:", hours)
# print("Minutes:", minutes)

# hours, minutes = convert_time(48)
# print("Hours:", hours)
# print("Minutes:", minutes)


# 33]
# def calculate_marks(mark_1, mark_2, mark_3):
#     total = mark_1 + mark_2 + mark_3
#     average = total / 3
#     return total, average

# total, average = calculate_marks(70, 80, 90)
# print("Total:", total)
# print("Average:", average)

# total, average = calculate_marks(45, 55, 65)
# print("Total:", total)
# print("Average:", average)

# total, average = calculate_marks(100, 90, 80)
# print("Total:", total)
# print("Average:", average)


# 34]
# def calculate_final_price(price, discount):
#     discount_amount = price * discount / 100
#     final_price = price - discount_amount
#     return discount_amount, final_price

# discount, final_price = calculate_final_price(1000, 10)
# print("Discount:", discount)
# print("Final price:", final_price)

# discount, final_price = calculate_final_price(2500, 20)
# print("Discount:", discount)
# print("Final price:", final_price)

# discount, final_price = calculate_final_price(800, 5)
# print("Discount:", discount)
# print("Final price:", final_price)

# Section 2 — Default Arguments


# 35]
# def calculate_ticket_price(number_of_tickets, price_per_ticket=200):
#     return number_of_tickets * price_per_ticket

# print("Total:", calculate_ticket_price(2))
# print("Total:", calculate_ticket_price(4))
# print("Total:", calculate_ticket_price(3, 250))
# print("Total:", calculate_ticket_price(5, 150))


# 36]
# def calculate_salary(basic_salary, bonus=1500, deduction=500):
#     return basic_salary + bonus - deduction

# print("Salary:", calculate_salary(20000))
# print("Salary:", calculate_salary(25000, 3000))
# print("Salary:", calculate_salary(30000, 4000, 1000))

# Section 3 — Keyword Arguments and Combining Arguments


# 37]
# def display_profile(name, age, city, course):
#     print("--------- STUDENT PROFILE ---------")
#     print("Name   :", name)
#     print("Age    :", age)
#     print("City   :", city)
#     print("Course :", course)
#     print("-----------------------------------")

# display_profile(name="Riya", age=18, city="Ahmedabad", course="B.Tech")
# display_profile(course="BCA", city="Surat", age=20, name="Aman")
# display_profile(name="Neha", age=19, city="Vadodara", course="B.Sc")


# 38]
# def recharge_details(customer_name, amount, validity=28, data_per_day=1.5):
#     print("Customer Name:", customer_name)
#     print("Recharge Amount:", amount)
#     print("Validity:", validity, "days")
#     print("Data Per Day:", data_per_day, "GB")
#     print()

# recharge_details("Rohan", 299)
# recharge_details("Priya", 399, 56)
# recharge_details("Aman", 199, data_per_day=2.0)
# recharge_details(amount=599, data_per_day=3.0, validity=84, customer_name="Neha")


# 39]
# def create_order(item_name, quantity, price_per_item=100, delivery_charge=40):
#     item_cost = quantity * price_per_item
#     final_amount = item_cost + delivery_charge
#     return item_cost, final_amount

# item_cost, final_amount = create_order("Pen", 5)
# print("Item:", "Pen")
# print("Item Cost:", item_cost)
# print("Final Amount:", final_amount)

# item_cost, final_amount = create_order("Book", 2, price_per_item=150)
# print("Item:", "Book")
# print("Item Cost:", item_cost)
# print("Final Amount:", final_amount)

# item_cost, final_amount = create_order("Bag", 1, price_per_item=800, delivery_charge=60)
# print("Item:", "Bag")
# print("Item Cost:", item_cost)
# print("Final Amount:", final_amount)

# item_cost, final_amount = create_order("Bottle", 3, delivery_charge=30, price_per_item=120)
# print("Item:", "Bottle")
# print("Item Cost:", item_cost)
# print("Final Amount:", final_amount)


# 40]
# def calculate_course_fee(course_name, base_fee, discount=10, registration_charge=500):
#     discount_amount = base_fee * discount / 100
#     fee_after_discount = base_fee - discount_amount
#     final_fee = fee_after_discount + registration_charge
#     return discount_amount, final_fee

# discount_amount, final_fee = calculate_course_fee("Python", 10000)
# print("Course:", "Python")
# print("Discount:", discount_amount)
# print("Final Payable Fee:", final_fee)

# discount_amount, final_fee = calculate_course_fee("Java", 15000, discount=20)
# print("Course:", "Java")
# print("Discount:", discount_amount)
# print("Final Payable Fee:", final_fee)

# discount_amount, final_fee = calculate_course_fee("Web Development", 20000, discount=15, registration_charge=1000)
# print("Course:", "Web Development")
# print("Discount:", discount_amount)
# print("Final Payable Fee:", final_fee)

# discount_amount, final_fee = calculate_course_fee("Data Science", 25000, registration_charge=1500, discount=25)
# print("Course:", "Data Science")
# print("Discount:", discount_amount)
# print("Final Payable Fee:", final_fee)
