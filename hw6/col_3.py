"""
дан словарь
d = {'one':11, 'two':22, 'hello':'python', True:False}
запросить номер элемента и удалить его из словаря с помощью del.

"""



d = {'one':11, 'two':22, 'hello':'python', True:False}

temp = int(input('пожалуйста, введите номер элемента для удаления: '))
del d[list(d.keys())[temp - 1]]
print('\nсловарь после удаления элемента:\n', d, end = '\n\n')