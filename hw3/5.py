'''
Запросить количество секунд. 
Вывести на экран время в формате ЧЧ:ММ:СС равное эти секундам.
Пример: 35457 -> 09:50:57
Сделать 2 варианта с форматной строкой и без.

'''



seconds = int(input('пожалуйста, введите количество секунд: '))

hours = seconds // 3600
minutes = seconds % 3600 // 60
seconds = seconds % 60

print(int(hours // 10), int(hours % 10), ':', int(minutes // 10), int(minutes % 10), ':', int(seconds // 10), int(seconds % 10), sep = '')
print(f"{hours:02}:{minutes:02}:{seconds:02}")