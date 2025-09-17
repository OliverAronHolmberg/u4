# Gör ett program som väntar på inmatning och om man skriver q så slutar programmet annars skriver den ut vad man skrev

while True:
    text = input("Write anything, (q to exit): ")
    if text == "q":
        break
    else:
        print(text)
        continue


# Skriv ut något som användaren skriver in 10 gånger med kommandon input() & for loop

text = input("Write anything: ")

for _ in range(10):
    print(text)

# Skriv ut samtliga heltal mellan 1 och 10

for i in range(10):
    print(i + 1)

#  Skriv ut samtliga heltal mellan 1 och y
while True:
    try:
        y = int(input("Write the number y: "))
        break
    except:
        print("Error, please write a valid number")

for i in range(1, y + 1):
    print(i)

# Gör ett program som skriver ut gångertabeller med nästlade for-loopar
for i in range(1, 11):
    print(f"{i}:ans gånger tabell")
    for y in range(1, 11):
        print(f"{i} * {y} = {i*y}")

#  ÖVERKURS: Skapa ett program som manuellt (ej med **) upphöjer ett tal med for-loop

while True:
    try:    
        number = int(input("Write a number: "))
        exponent = int(input("Write the exponent: "))
        break
        
    except:
        print("Error, please write a number")

result = 1
for _ in range(exponent):
    result *= number

print(result)