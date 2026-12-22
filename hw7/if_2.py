'''
запросить у пользователя логин пароль и возраст
вывести доступ разрешен:
    логин:admin   пароль:123456    возраст: любой    
    логин:vasya   пароль: vas123   возраст: менее 60
    логин:guest   пароль: любой    возраст:более 18
    
в остальных случаях - "доступ запрещен".

'''



user_login = input('пожалуйста, введите логин: ')
user_password = input('пожалуйста, введите пароль: ')
user_age = input('пожалуйста, введите возраст: ')

if (not user_age.isdigit() or int(user_age) >= 123):
    print('\nдоступ запрещен (введено некорректное значение возраста)')
else:
    if user_login == 'admin':
        if user_password == '123456':
            print('\nдоступ разрешен')
        else:
            print('\nдоступ запрещен')
    elif user_login == 'vasya':
        if user_password == 'vas123':
            if int(user_age) < 60:
                print('\nдоступ разрешен')
            else:
                print('\nдоступ запрещен')
        else:
            print('\nдоступ запрещен')
    elif user_login == 'guest':
        if int(user_age) > 18:
            print('\nдоступ разрешен')
        else:
            print('\nдоступ запрещен')
    else:
        print('\nдоступ запрещен')