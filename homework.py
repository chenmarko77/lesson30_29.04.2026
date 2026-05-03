# 3️⃣ Важливі дати  +75 🟡 

# Використовуючи модуль datetime, розробіть скрипт, який дозволяє
#  користувачу вводити важливі дати (наприклад, дні народження) 
# та зберігає їх у форматі datetime. Програма 
# повинна вміти показувати скільки днів залишилось до кожної з дат. 
# Підказка: віднімайте від майбутньої дати сьогоднішню.


from datetime import datetime
now = datetime.now()
input_date_month = int(input("Enter month: "))
input_date_day = int(input("Enter day: "))
input_date = datetime(now.year, input_date_month, input_date_day)
if input_date < now:
    input_date = datetime(now.year + 1, input_date_month, input_date_day)


print(f"Days left before input date: {(input_date - now).days + 1}")



##################################################



# 1️⃣  Перевірка списку +40 🟡 

# Створіть список випадкових чисел та використайте all() для перевірки, 
# чи всі числа відповідають заданій умові (наприклад, всі числа більші за 10).
#  Якщо умова виконується, виведіть сортований список за допомогою sorted().


import random
random_numbers = [random.randint(1, 100) for _ in range(10)]
print(random_numbers)
if all(num > 10 for num in random_numbers):
    print(sorted(random_numbers))