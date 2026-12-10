'''
Дана строка - "Это тестовая <start>строка для изучения<end> строковых операций". 
Программа должна вывести на экран текст из данной строки     
заключенный между тэгами <start> и <end>. 
Программа должна работать с любой другой строкой с подобными тэгами.

'''



test_string = 'Это тестовая <start>строка для изучения<end> строковых операций'

start_ind = test_string.find('<start>') + 7
end_ind = test_string.find('<end>')
res_string = test_string[start_ind:end_ind:1]

print('\n' + res_string + '\n')