from datetime import datetime
from typing import Optional
from zoneinfo import ZoneInfo



transaction_212: datetime = datetime(year=2026, month=12, day=8, hour=22, minute=30, tzinfo=ZoneInfo('America/Los_Angeles'))
transaction_213: datetime = datetime(year=2026, month=12, day=8, hour=4, minute=35, tzinfo=ZoneInfo('Asia/Tokyo'))

def process_transaction(transaction: datetime) -> Optional[datetime]:
    datetime_utc = datetime.now(tz=ZoneInfo("UTC"))
    transaction_utc_time = transaction.astimezone(tz=ZoneInfo("UTC"))
    print(transaction_utc_time)

    if datetime_utc.date() == transaction_utc_time.date():
        print(f"Processing transaction for payout...")
        return transaction_utc_time
    return None

print(
    process_transaction(transaction_212)
)