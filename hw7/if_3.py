'''
Запросить 3 числа. Вывести наибольшее  из них. Решить используя if.
'''



num1 = float(input('пожалуйста, введите первое число: '))
num2 = float(input('пожалуйста, введите второе число: '))
num3 = float(input('пожалуйста, введите третье число: '))

max_num = num1
if num2 > max_num:
    max_num = num2
if num3 > max_num:
    max_num = num3
print('\nнаибольшее из введенных чисел: ', max_num)