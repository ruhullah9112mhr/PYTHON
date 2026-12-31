print("  --Count The Notes--")
ammount = int(input("ENTER THE WITHDRAWAL AMMOUNT:\n"))

hundred = ammount // 100
remain1 = ammount % 100
fifty   = remain1 // 50
remain2 = remain1 % 50
ten     = remain2 // 10
remain3 = remain2 % 10
five    = remain3 // 5
remain4 = remain3 % 5
one     = remain4

print("One Hundred tk notes:", hundred, "\nFifty tk notes:", fifty, "\nTen tk notes:", ten, "\nFive tk notes:", five, "\nOne tk notes:", one)
