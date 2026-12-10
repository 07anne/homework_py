'''
Программа должна запросить слово и вывести его на экран наоборот.
'''



word = input('пожалуйста, введите слово: ')

word_reversed = word[::-1]

print('\n', word_reversed, sep= '', end = '\n\n')