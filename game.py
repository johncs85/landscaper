money = 0
tool = "teeth"

tools = {
    "teeth": (1, 5, "scissors"),
    "scissors": (5, 25, "push mower"),
    "push mower": (50, 250, "battery mower"),
    "battery mower": (100, 500, "students"),
    "students": (250, None, None)
}

print("Welcome to Landscaper!")
print("You start with only your TEETH to cut grass.")
print("Type 'work' to cut grass, 'buy' to upgrade, or 'status' to see your progress.\n")

while True:
    # WIN CONDITION
    if tool == "students" and money >= 1000:
        print("\n🎉 YOU WIN! 🎉")
        print("Your team of students have earned $1000!")
        break

    action = input("\nWhat would you like to do? (work / buy / status / quit): ").lower()

    # Earn money with current tool
    if action == "work":
        earn = tools[tool][0]
        money += earn
        print(f"You use your {tool} and earn ${earn}. You now have ${money}.")
    
    