"""
1. Запросить у пользователей имя и отзыв о магазине. 
Программа должна запрашивать данные пока не введено слово "stop". 
Все данные сложить в словарь.
    -распечатать количество отзывов
    -распечатать отдельно имена пользователей
    -распечатать отдельно отзывы

"""

user_reviews = {}

while True:
    temp1 = input('пожалуйста, введите ваше имя: ')
    if temp1.strip().lower() == 'stop':
        break
    else:
        temp2 = input('пожалуйста, введите ваш отзыв: ')
        if temp2.strip().lower() == 'stop':
            break
        else:
            user_reviews[temp1] = temp2
            print('')

print('\nколичество отзывов: ', len(user_reviews))
print('\nимена пользователей:')
names = user_reviews.keys()
for item in names:
    print('-', item)
print('\nотзывы:')
reviews = user_reviews.values()
for item in reviews:
    print('-', item)