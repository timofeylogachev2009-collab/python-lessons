a = int(input())
if a == 0:
    print('зеленый')
elif 1 <= a <= 10 or 1 <= a < 28:
    if a % 2 == 0:
        print('черное')
    elif a % 2 == 1:
        print('красное')
elif 11 <= a < 18 or 29 <= a < 36:
    if a % 2 == 0:
        print('красное')
    elif a % 2 == 1:
        print('черное')
else:
    print('ошибка ввода')
