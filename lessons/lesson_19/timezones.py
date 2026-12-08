from zoneinfo import ZoneInfo, available_timezones
from datetime import datetime

kyiv_tz = ZoneInfo('Europe/Kyiv')
paris_tz = ZoneInfo('Europe/Paris')
kuala_lumpur_tz = ZoneInfo('Asia/Kuala_Lumpur')
utc_tz = ZoneInfo('UTC')

war_start: datetime = datetime(year=2022, month=2, day=24, hour=3, minute=40, tzinfo=kyiv_tz)


all_timezones = available_timezones()

eu_timezones = [tz for tz in all_timezones if tz.startswith('Europe/')]

print(all_timezones)
print(eu_timezones)



datetime_now_kyiv = datetime.now(tz=kyiv_tz)
datetime_now_paris = datetime.now(tz=paris_tz)
datetime_now_kuala_lumpur = datetime.now(tz=kuala_lumpur_tz)


print(datetime_now_kyiv)
print(datetime_now_paris)
print(datetime_now_kuala_lumpur)

print(datetime_now_kyiv.tzinfo)
print(datetime_now_kyiv.tzname())

print(datetime_now_paris.tzinfo)
print(datetime_now_paris.tzname())


is_equal_paris_kuala_lumpur_date: bool = datetime_now_paris.date() == datetime_now_kuala_lumpur.date()
is_equal_paris_kyiv_date: bool = datetime_now_paris.date() == datetime_now_kyiv.date()
is_equal_paris_kyiv_time: bool = datetime_now_paris.time() == datetime_now_kyiv.time()

print(is_equal_paris_kuala_lumpur_date)
print(is_equal_paris_kyiv_date)
print(is_equal_paris_kyiv_time)



# astimezone() - converting datetime object to another tz


war_start_kuala_lumpur = war_start.astimezone(kuala_lumpur_tz)
war_start_paris = war_start.astimezone(paris_tz)
war_start_utc = war_start.astimezone(utc_tz)


print(war_start_kuala_lumpur)
print(war_start_paris)
print(war_start_utc)


# replace - replacing timezone (or other attrs)

# la_tz = ZoneInfo('America/Los_Angeles')
# la_war_start = war_start.replace(tzinfo=la_tz)
#
# print(la_war_start)



