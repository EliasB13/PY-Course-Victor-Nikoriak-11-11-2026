# AI log: none

days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

week = {index + 1: day for index, day in enumerate(days)}
reverse_week = {day: index + 1 for index, day in enumerate(days)}

# prediction: 
# days[0] - 'Monday'
# week[1] - 'Monday'
# reverse_week['Sunday'] - 7

print(week)
print(reverse_week)