ma = input("Is this temperature in Celsius or Fahrenheit (C/F): ")
te = float(input("Enter the temperature: "))

if ma == "C" or ma =="c":
    te =round((9 * te)/5 + 32,1)
    print(f"The temperature in Fahrenheit is: {te}")
elif ma == "F" or ma =="f":
    te = (te - 32) * 5 / 9
    print(f"The temperature in Celsius is: {te}")
else:
    print(f"{ma} is not a valid input")