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
    # WIN Scenario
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
    
    # Lanscaper can buy tool
    elif action == "buy":
        earn, cost, next_tool = tools[tool]

        if next_tool is None:
            print("You already have the best team. No more upgrades.")
            continue

        if money >= cost:
            money -= cost
            tool = next_tool
            print(f"You bought {tool}! You now have ${money}.")
        else:
            print(f"You need ${cost}, but only have ${money}. Keep working!")

    # show current status
    elif action == "status":
        print(f"Current tool: {tool}")
        print(f"Money: ${money}")

    # QUIT
    elif action == "quit":
        print("Thanks for playing!")
        break

    else:
        print("Invalid command. Try again.")    