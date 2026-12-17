"""
Запросить фразу 
    - вывести на экран количество уникальных символов
    - вывести на экран количество уникальных слов
    -* вывести символ который встречался чаще всего

"""



phrase = input('пожалуйста, введите любую фразу: ')

chars = set(phrase)
words = set(phrase.split())
freqs = dict(zip(chars, map(phrase.count, chars)))
res = sorted(zip(freqs.values(), freqs.keys()), reverse = 1)

print('\nколичество уникальных симоволов:', len(chars))
print('количество уникальных слов:', len(words))
print('символ, который встречается чаще всего:', res[0][1], end = '\n\n')