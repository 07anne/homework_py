"""
Даны 4 переменные - a1, a2, a3, a4.
1 - вывести True если все они дробные числа
2 - вывести True если одна из них строка
3 - вывести True если  одна пара переменных является целочисленным типом. 
    Пары могут образовать только следующие переменные - a1-a3, a2-a4, a3-a4"
"""



a1, a2, a3, a4 = 77, 0.7, -17, '-0.7'

all_floats = True
for val in (a1, a2, a3, a4):
    if isinstance(val, (int, float)) and not isinstance(val, bool):
        if float(val).is_integer():
            all_floats = False
            break
    elif isinstance(val, str):
        check = val.strip().lstrip('-').replace('.', '', 1)
        if not check.isdigit() or float(val).is_integer():
            all_floats = False
            break
    else:
        all_floats = False
        break

if all_floats:
    print('1. true (все переменные - дробные числа)')
else:
    print('1. false (не все переменные - дробные числа)')


if (isinstance(a1, str) or isinstance(a2, str)
    or isinstance(a3, str) or isinstance(a4, str)):
    print('2. true (одна из переменных - строка)')
else:
    print('2. false (среди переменных нет ни одной строки)')

if ((isinstance(a1, int) and isinstance(a3, int))
    or (isinstance(a2, int) and isinstance(a4, int))
    or (isinstance(a3, int) and isinstance(a4, int))):
    print('3. true (одна из указанных пар относится к целочисленному типу)')
else:
    print('3. false (ни одна из указанных пар не относится к целочисленному типу)')