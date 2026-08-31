time = input("Enter time (HH:MM): ")

hour = int(time[0:2])
minute = int(time[3:5])

# 24-hour time ko 12-hour clock mein convert
hour = hour % 12

# Minute hand ka angle
minute_angle = minute * 6

# Hour hand ka angle
hour_angle = hour * 30 + minute * 0.5

# Dono ke beech ka angle
angle = abs(hour_angle - minute_angle)

# Smallest angle
if angle > 180:
    angle = 360 - angle

print(f"{angle:.3f}")