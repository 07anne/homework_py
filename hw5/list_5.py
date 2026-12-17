'''
Дан список
['samsung', 'lg', 'xerox', 'bosch']
Удалить элемент с именем 'xerox'
Добавить элемент на 2 место 'indesit'

'''



tech_list = ['samsung', 'lg', 'xerox', 'bosch']

tech_list.remove('xerox')
tech_list.insert(1, 'indesit')
print('список после проведенных преобразований:\n', tech_list, end = '\n\n')