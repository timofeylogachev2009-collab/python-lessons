import random

print("Генератор случайных чисел")

start = int(input("От кого числа начать? (например, 1):"))
end = int(input("До какого числа закончить?(например,100):"))

random_number = random.randint(start, end)

print(f"\nБарабанная дробь...")
print(f"\nТвоё число: {random_number}!")