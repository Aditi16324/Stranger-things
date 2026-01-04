rint("WELCOME TO THE STRANGER THINGS HAWKINS SURVIVAL TEST")


print("Rate yourself on a scale of 1 to 10")

intelligence = int(input("Enter your intelligence level: "))
courage = int(input("Enter your courage level: "))
friends = int(input("Enter your friend support level: "))
luck = int(input("Enter your luck level: "))




print("RESULTS")
print("Your total survival score is:", total_score)

if total_score >= 35:
    print("You will easily survive Hawkins.")
    print("You are part of the main Stranger Things gang.")
elif total_score >= 28:
    print("You may survive, but Hawkins will test you.")
    print("Stay alert and trust your friends.")
elif total_score >= 20:
    print("Survival is risky.")
    print("Avoid the Upside Down at all costs.")
else:
    print("Hawkins is extremely dangerous for you.")
    print("Leaving the town is your best option.")

print("FINAL MESSAGE")

print("Friends don't lie.")
print("Never go alone.")
print("Keep your walkie-talkie charged.")
print("Good luck surviving Hawkins!")
