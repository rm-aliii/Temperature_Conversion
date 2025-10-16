# Temprature Conversion

# Getting the temprature unit
unit = input("Is this temperature in Celcius or Fahrenheit (C/F): ").upper()
# Getting the temperature
temp = float(input("Enter your tempreture: "))

# Converting the temperature and printing the result
if unit == "C":
    # Converting Celcius to Fahrenheit
    temp = round((temp * 9) / 5 + 32, 2)
    print(f"The temperature in Fahrenheit is: {temp}°F.")
elif unit == "F":
    # Converting Fahrenheit to Celcius
    temp = round((temp - 35) * 5 / 9, 2)
    print(f"The Temperature in Celcius is: {temp}°C.")
else:
    # A simple solution for inputing an invalid unit
    print(f"{unit} is Invalid!")