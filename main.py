import calendar  # importing calendar module

# display all months
for month in calendar.month_name:
    if month:  # to skip the empty first element
        print(month)
