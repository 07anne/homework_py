"""
*
Написать программу калькулятор которая предлагает 
ввести пример для решения пока пользователь не введет команду "стоп"
Программа должна решить пример и запросить следующий.
При вводе команды "стоп" программа завершается.
Поддерживаемые операции: + - * ** /
Пример:
    Введите пример или 'стоп' для завершения: 2 + 2
    Ответ: 4
    Введите пример или 'стоп' для завершения: 16 / 8
    Ответ: 2
    Введите пример или 'стоп' для завершения: 1651+
    Неправильный формат. Пример: '2 + 4'


eval() exec() нельзя
"""



calc_str = input('пожалуйста, введите пример: ')

while calc_str.strip().lower() not in ('стоп', 'stop'):
    values = calc_str.split()

    if len(values) == 3:
        check_num_1 = values[0].lstrip('-').replace('.', '', 1)
        check_num_2 = values[2].lstrip('-').replace('.', '', 1)

        if check_num_1.isdigit() and check_num_2.isdigit():
            num_1 = float(values[0])
            num_2 = float(values[2])

            if values[1] == '+':
                res = num_1 + num_2
                print('ответ: ', res)
            elif values[1] == '-':
                res = num_1 - num_2
                print('ответ: ', res)
            elif values[1] == '*':
                res = num_1 * num_2
                print('ответ: ', res)
            elif values[1] == '**':
                res = num_1 ** num_2
                print('ответ: ', res)
            elif values[1] == '/':
                if num_2 == 0:
                    print('ошибка! деление на 0')
                else:
                    res = num_1 / num_2
                    print('ответ: ', res)
            else:
                print('ошибка! введен неизвестный оператор')
        else:
            print('ошибка! операнды должны быть числами (дробная часть через точку)')
    else:
        print('ошибка! неверный формат ввода. пример: 2 + 4')

    calc_str = input('введите пример или stop для завершения: ')