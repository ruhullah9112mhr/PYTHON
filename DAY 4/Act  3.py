print("     __Percentage Calculator__\n")

math = int(input("Enter your Math exam's result: "))
science = int(input("Enter your Science exam's result: "))
english = int(input("Enter your English exam's result: "))
bangla = int(input("Enter your Bangla exam's result:" ))

sum = math + science + english + bangla

print("\n\nSum of all your subjects: ", sum)

percentage = sum / 4

print("\nPercentage of all your subjects: ", percentage, "%", sep="")
