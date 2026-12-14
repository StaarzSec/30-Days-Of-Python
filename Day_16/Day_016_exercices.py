from datetime import datetime

now = datetime.now()

# 1 :
print(now.day, now.month, now.year, now.hour, now.minute, now.timestamp())

# 2 :
print(now.strftime('%m/%d/%Y, %H:%M:%S'))

# 3 :
print(datetime.strptime('5 December, 2019', '%d %B, %Y'))

# 4 :
print(datetime(now.year + 1, 1, 1) - now)

# 5 :
print(now - datetime(1970, 1, 1))

# 6 :
# - time series analysis
# - timestamps of activities in an application
# - dates of blog posts
