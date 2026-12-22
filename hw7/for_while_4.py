'''
Запросить высоту елочки - число от 3 до 20. 
Напечатать на экране елочку где ее высота равна числу строк. 
Пример елочки из 4 строк:
   *
  ***
 *****
*******



* - добавить над елочки снежинки


'''



height_str = input('пожалуйста, введите желаемую высоту елочки: ')
print('\n')

if not (height_str.isdigit() and 3 <= int(height_str) <= 20):
    print('ошибка! нарушены требования к вводу')
else:
    height = int(height_str)

    temp = ''
    width = height * 2 - 1
    for i in range(height):
        temp = '*' * ((i + 1) * 2 - 1)
        print(f'{temp: ^{width}}')

    print('\n\n\n')

    for i in range(3):
        temp = ''
        for j in range(width):
            if not ((j + 2 * i - 1) % 5):
                temp += '•'
            else:
                temp += ' '
        print(temp)

    for i in range(height):
        temp = ''
        border_1 = height - i - 1
        border_2 = width - height + i
        for j in range(width):
            if j >= border_1 and j <= border_2:
                temp += '*'
            else:
                if not ((j + 2 * (i + 3) - 1) % 5):
                    temp += '•'
                else:
                    temp += ' '
        print(temp)