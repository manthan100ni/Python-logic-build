# Take time (hours and minutes) and print the smaller angle between the hour and minute hands

hours = int(input("Enter hours (1-12): "))
minutes = int(input("Enter minutes (0-59): "))

hour_angle = 30 * hours + 0.5 * minutes
minute_angle = 6 * minutes

angle = abs(hour_angle - minute_angle)

smaller_angle = min(angle, 360 - angle)

print("Smaller angle =", smaller_angle, "degrees")