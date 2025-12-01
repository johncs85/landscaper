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

