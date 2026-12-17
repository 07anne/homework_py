'''
Запросить по очереди у пользователя 5 имен. Добавить все в список. 
Отсортировать. 
Вывести на экран.
Вывести True при наличии в списке имени 'Вася'
'''



names_list = []

names_list.append(input('пожалуйста, введите первое имя: ').lower())
names_list.append(input('пожалуйста, введите второе имя: ').lower())
names_list.append(input('пожалуйста, введите третье имя: ').lower())
names_list.append(input('пожалуйста, введите четвертое имя: ').lower())
names_list.append(input('пожалуйста, введите пятое имя: ').lower())

names_list.sort()
print('\nимена:\n', names_list, end = '\n\n')
print('в списке имен есть "вася"?\n', bool(names_list.count('вася')), end = '\n\n')