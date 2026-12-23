from datetime import datetime, timedelta

now: datetime = datetime.now()
war_start = datetime(year=2022, month=2, day=24, hour=3, minute=40)



offset: timedelta = now - war_start

timedelta_3_weeks = timedelta(weeks=3)

in_3_weeks = now + timedelta_3_weeks


def get_timedelta(dt1: datetime, dt2: datetime) -> timedelta:
    return abs(dt1 - dt2)


print(get_timedelta(war_start, now))

