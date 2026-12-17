'''
Дан произвольный список. Вывести на экран в обратном порядке. 
Задачу решить 2мя способами. 
'''



original_list = [1, 2, 3, 4, 5, 6, 7]
print('исходный список:\n', original_list, end = '\n\n')
print ('отсортирован через [::-1]:\n', original_list[::-1], end = '\n\n')
original_list.reverse()
print('отсортирован через reverse:\n', original_list, end = '\n\n')