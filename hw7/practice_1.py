"""
разобраться как работает программа weather.py 


Переделать программу с погодой так что бы она 
запрашивала город а в ответ выдавала подробную информацию 
в консоль о погоде в этом городе в красивом формате.
"""



from pyowm import OWM
from pyowm.utils.config import get_default_config
from pprint import pprint
from datetime import datetime, timedelta, timezone

config_dict = get_default_config()
config_dict['language'] = 'ru'

owm = OWM('f6bfdafef5db38415178b175ab86b059', config_dict)
mgr = owm.weather_manager()

city = input('введите город: ').strip()

owm_data = mgr.weather_at_place(city)
owm_data_dict = owm_data.to_dict()
# pprint(owm_data_dict)

loc_dict = owm_data_dict['location']
# pprint(loc_dict)
weather_dict = owm_data_dict['weather']
# pprint(weather_dict)
temp_dict = owm_data_dict['weather']['temperature']
# pprint(temp_dict)
wind_dict = owm_data_dict['weather']['wind']
# pprint(wind_dict)

temp_actual_cels = round(temp_dict['temp'] - 273.15, 0)
temp_feels_like_cels = round(temp_dict['feels_like'] - 273.15, 0)
temp_min_cels = round(temp_dict['temp_min'] - 273.15, 0)
temp_max_cels = round(temp_dict['temp_max'] - 273.15, 0)

pressure_mmhg = round(weather_dict["pressure"]["press"] * 0.750062)

city_timezone = timezone(timedelta(seconds = owm_data_dict['weather']['utc_offset']))
reference_loc_time = datetime.fromtimestamp(owm_data_dict['weather']['reference_time'], tz = city_timezone).strftime('%H:%M')
sunrise_loc_time = datetime.fromtimestamp(weather_dict['sunrise_time'], tz = city_timezone).strftime('%H:%M')
sunset_loc_time = datetime.fromtimestamp(weather_dict['sunset_time'], tz = city_timezone).strftime('%H:%M')

print('\n' + '≈' * 42)
print(f'погода в городе:  {loc_dict['name']} ({loc_dict['country']})')
print(f'по данным на:     {reference_loc_time} по местному времени')
print('≈' * 42)
print(f'описание:         {weather_dict['detailed_status']}')
print('~' * 42)
print(f'температура:      {temp_actual_cels}°C (ощущается как {temp_feels_like_cels}°C)')
print(f'мин / макс:       {temp_min_cels}°C / {temp_max_cels}°C')
print('')
print(f'влажность:        {weather_dict['humidity']}%')
print(f'облачность:       {weather_dict['clouds']}%')
print(f'скорость ветра:   {wind['speed']} м/с')
print(f'давление:         {pressure_mmhg} мм рт. ст.')
print('~' * 42)
print(f'восход:           в {sunrise_loc_time} по местному времени')
print(f'закат:            в {sunset_loc_time} по местному времени')
print('≈' * 42)