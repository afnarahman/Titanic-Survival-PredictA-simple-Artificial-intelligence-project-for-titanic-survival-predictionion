print("TITANIC SURVIVAL PREDICTION")

age = int(input("Enter Age: "))
gender = input("Enter Gender (male/female): ").lower()
pclass = int(input("Enter Passenger Class (1, 2, 3): "))

if gender == "female":
    print("Prediction: Survived")
elif gender == "male" and pclass == 1 and age < 50:
    print("Prediction: Survived")
else:
    print("Prediction: Not Survived")