# Write your solution here
from datetime import datetime
day=int(input("Day: "))
month=int(input("Month: "))
year=int(input("Year: "))
birth_day=datetime(year,month,day)
eve_new_millennium=datetime(1999,12,31)
difference=(eve_new_millennium-birth_day).days
if difference>=0:
    print(f"You were {difference} days old on the eve of the new millennium.")
else:
    print("You weren't born yet on the eve of the new millennium.")