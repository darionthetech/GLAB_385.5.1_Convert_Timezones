import pytz
from datetime import datetime

# create a function with pytz to convert timezones

# accepts 3 parameters:
# dt - the date/time
# from_tz - for current tz
# to_tz - timezone to convert time to
def convert_time_zone(dt, from_tz, to_tz):

    # create timezone objects
    # taking timezone string and creating special tz object with pytz 
    from_tz = pytz.timezone(from_tz)
    to_tz = pytz.timezone(to_tz)

    # convert/add the datetime object to the from_tz if necessary
    # setting the tz attribute
    dt = dt.replace(tzinfo=from_tz)
# converting datetime to new timezone
    dt = dt.astimezone(to_tz)

    return dt



# --------------------------------
# using created function
today_datetime = datetime(2023, 1, 1, 12, 30, 45)

from_timezone = 'US/Eastern'
to_timezone = 'Australia/Melbourne'

converted_time = convert_time_zone(today_datetime, from_timezone, to_timezone)

print(converted_time)
