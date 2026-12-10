'''
Программа должна запросить несколько цифр через пробел 
    - выдать их общую сумму
    - выдать максимальную цифру
    - выдать среднее арифметическое

'''



numbers = input('пожалуйста, введите несколько чисел через пробел: ')

numbers = list(map(int, numbers.split()))
numbers_sum = sum(numbers)
numbers_max = max(numbers)
numbers_avg = sum(numbers) / len(numbers)

print('', numbers_sum, numbers_max, numbers_avg, sep = '\n- ', end = '\n\n')