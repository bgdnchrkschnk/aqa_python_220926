from datetime import datetime



datetime_string_1 = "2024-11-30 17:55:59"
datetime_string_2 = "24-17-03T5:55:30 PM"
datetime_string_3 = "20-02-20 8:55:30.255 -0200"

datetime_1 = datetime.strptime(datetime_string_1, '%Y-%m-%d %H:%M:%S')

datetime_1_year = datetime_1.year
datetime_1_month = datetime_1.month
datetime_1_day = datetime_1.day
datetime_1_hour = datetime_1.hour
datetime_1_minute = datetime_1.minute
datetime_1_second = datetime_1.second

print(datetime_1_year, datetime_1_month, datetime_1_day, datetime_1_hour)

datetime_2 = datetime.strptime(datetime_string_2, '%y-%d-%mT%H:%M:%S %p')

datetime_2_year = datetime_2.year
datetime_2_month = datetime_2.month
datetime_2_day = datetime_2.day
datetime_2_hour = datetime_2.hour
datetime_2_minute = datetime_2.minute
datetime_2_second = datetime_2.second
print(datetime_2_year, datetime_2_month, datetime_2_day, datetime_2_hour, datetime_2_minute)

datetime_3 = datetime.strptime(datetime_string_3, '%y-%m-%d %H:%M:%S.%f %z')

datetime_3_year = datetime_3.year
datetime_3_month = datetime_3.month
datetime_3_day = datetime_3.day
datetime_3_hour = datetime_3.hour
datetime_3_minute = datetime_3.minute
datetime_3_second = datetime_3.second
datetime_3_tz = datetime_3.tzinfo


print(datetime_3_year, datetime_3_month, datetime_3_day, datetime_3_hour, datetime_3_minute,
      datetime_3_second, datetime_3_tz)


# -------------------------------------------------------

war_start: datetime = datetime(year=2022, month=2, day=24, hour=3, minute=40)

war_start_string = war_start.strftime('%y-%m-%d %H:%M:%S.%f %z')
war_start_iso = war_start.isoformat()
print(war_start_string)
print(war_start_iso)