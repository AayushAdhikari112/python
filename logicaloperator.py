

# temp = 25
# is_raining = False

# if temp > 35 or temp < 0  or is_raining:
#  print("The outdoor event is cancelled")
# else:
#  print("The outdoor event is still scheduled")


temp = 25
is_sunny = True

if temp >= 28 and is_sunny:
    print("Its hot outside")
    print("Its is sunny")
elif temp <= 0 and is_sunny:
    print("Its cold outside")
    print("Its sunny")

elif 28 > temp > 0 and is_sunny:
    print("Its warm outside")
    print("Its sunny")