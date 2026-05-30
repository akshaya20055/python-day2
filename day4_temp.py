def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9


print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

choice = input("Choose option (1/2): ")

temperature = float(input("Enter temperature: "))

if choice == "1":
    print("Converted Temperature:",
          celsius_to_fahrenheit(temperature))

elif choice == "2":
    print("Converted Temperature:",
          fahrenheit_to_celsius(temperature))

else:
    print("Invalid Choice")

