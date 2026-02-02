num = input('Введите число ')
digit = list(map(int, num))
last_digit = digit[-1]

count_3 = 0
for i in digit:
    if i == 3:
        count_3 += 1
print(f'Цифра 3 встречается {count_3} раз')

count_last_digit = 0
for i in digit:
    if i == last_digit:
        count_last_digit += 1
print(f'Последняя цифра встречается {count_last_digit} раз')

count_even_digit = 0
for i in digit:
    if i % 2 == 0:
        count_even_digit += 1
print(f'Четные цифры встречаются {count_even_digit} раз')

summ_digit_over_5 = 0
for i in digit:
    if i > 5:
        summ_digit_over_5 += i
print(f'Сумма цифр больших 5 {summ_digit_over_5}')

proizvedenie_over_7 = 1
for i in digit:
    if i > 7:
        proizvedenie_over_7 *= i
print(f'Произведение цифр больших 7 {proizvedenie_over_7}')

count_5_or_0 = 0
for i in digit:
    if i == 5 or i == 0:
        count_5_or_0 += 1
print(f'Цифры 0 и 5 встречается {count_5_or_0} раз'
