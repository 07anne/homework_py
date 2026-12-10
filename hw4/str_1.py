'''
Программа должна запросить любую фразу и вывести на экран :
     - количество символов в данной фразе.
     - количество слов  в данной фразе. 
            Словом может считаться любой набор символов разделенный от 
            других пробелом и количеством символов больше или равных 1.
     -* количество гласных в данной фразе. Нельзя использовать if и for.

'''



phrase = input('введите любую фразу: ').lower()

vowels_number = (
     phrase.lower().count('а') +
    phrase.lower().count('е') +
    phrase.lower().count('ё') +
    phrase.lower().count('и') +
    phrase.lower().count('о') +
    phrase.lower().count('у') +
    phrase.lower().count('ы') +
    phrase.lower().count('э') +
    phrase.lower().count('ю') +
    phrase.lower().count('я') +
    phrase.lower().count('a') +
    phrase.lower().count('e') +
    phrase.lower().count('i') +
    phrase.lower().count('o') +
    phrase.lower().count('u') +
    phrase.lower().count('y')
)

print('\nколичество символов в вашей фразе: ', len(phrase))
print('количество слов в вашей фразе: ', len(phrase.split()))
print('количество гласных в вашей фразе: ', vowels_number, end = '\n\n')