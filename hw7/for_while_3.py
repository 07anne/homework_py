'''
Запросить любое число. Заменить каждую цифру этого числа буквой, 
у которой номер в алфавите равен этой цифре. 
Алфавит считаем от 0. a-0, b-1, c-3 и т.д.
Например: 13520 -> bdfca.
'''



num_str = input('пожалуйста, введите число: ')

check_str = num_str.lstrip('-').replace('.', '', 1)
if not check_str.isdigit():
    print('ошибка! введено не число')
else:
    res_str = ''
    
    for symbol in num_str:
        if symbol.isdigit():
            res_str += chr(ord('a') + int(symbol))
        else:
            res_str += symbol

    print('\n' + res_str)