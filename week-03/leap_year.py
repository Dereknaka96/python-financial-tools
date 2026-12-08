year = int(input("Introduce the year: "))

# Forma identada
if year % 400 == 0:
    print("Leap Year")
elif year % 100 == 0:
    print("Normal Year")
elif year % 4 == 0:
    print("Leap Year")
else:
    print("Normal Year")

# Forma conjunta
if (year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)):
    print("Leap Year")
else: 
    print("Normal Year")