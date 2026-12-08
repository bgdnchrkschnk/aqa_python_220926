import time
from datetime import datetime, date

def hello(delay):
    time.sleep(delay)
    print("hello world")

# ----------------------------------------- now()

now: datetime = datetime.now()


print(type(now), now)

year: int = now.year
month: int = now.month
day: int = now.day
hour: int = now.hour
minute: int = now.minute
second: int = now.second
microsecond: int = now.microsecond
tzinfo = now.tzinfo


print(year, month, day, hour, minute, second, microsecond)

war_start: datetime = datetime(year=2022, month=2, day=24, hour=3, minute=40)

war_start_year: int = war_start.year
war_start_month: int = war_start.month
war_start_day: int = war_start.day
war_start_hour: int = war_start.hour
war_start_minute: int = war_start.minute
war_start_second: int = war_start.second
war_start_microsecond: int = war_start.microsecond

print(war_start_year, war_start_month, war_start_day, war_start_hour, war_start_minute, war_start_second, war_start_microsecond)
print(war_start.tzinfo)


date_war_start: date = war_start.date()
time_war_start: time = war_start.time()

print(type(date_war_start), date_war_start)
print(type(time_war_start), time_war_start)



def is_year_leap(datetime_obj: datetime) -> bool:
    return datetime_obj.year % 4 == 0

datetime_2004 = datetime(year=2004, month=2, day=24)

print(
    is_year_leap(war_start),
    is_year_leap(datetime_2004),
)


# UNIX TIME
now_unix = now.timestamp()
war_start_unix = war_start.timestamp()

print(now_unix)
print(war_start_unix)

unix_no = int(time.time()) # unix time now
print(unix_no)