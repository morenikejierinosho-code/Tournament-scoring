


individuals = {}
teams = {}
events = {}
points = [10, 8, 6, 4, 2]

def add_individuals():
    print("Enter individual names (type DONE to stop):")
    while len(individuals) < 20:
        name = input("> ")
        if name == "DONE":
            break
        individuals[name] = 0
        print(name, "added")

def add_teams():
    print("Enter team names (type DONE to stop):")
    while True:
        team_name = input("Team name: ")
        if team_name == "DONE":
            break
        
        players = []
        print("Enter 5 players:")
        for i in range(5):
            players.append(input(f"Player {i+1}: "))
        
        teams[team_name] = {"players": players, "points": 0}
        print(team_name, "added")

def add_event():
    if len(events) == 5:
        print("You already have 5 events.")
        return
    
    name = input("Event name: ")
    event_type = input("INDIVIDUAL or TEAM: ")
    
    events[name] = {"type": event_type, "entrants": []}
    print(name, "event added")

def add_to_event():
    event_name = input("Event name: ")
    if event_name not in events:
        print("Event not found.")
        return
    
    event = events[event_name]
    print("Type names to add (DONE to stop):")
    
    if event["type"] == "INDIVIDUAL":
        print("Individuals:")
        for name in individuals:
            print("-", name)
    else:
        print("Teams:")
        for name in teams:
            print("-", name)

    while True:
        name = input("> ")
        if name == "DONE":
            break
        event["entrants"].append(name)
        print(name, "added to event")

def enter_results():
    event_name = input("Event name: ")
    if event_name not in events:
        print("Event not found.")
        return
    
    entrants = events[event_name]["entrants"]
    if not entrants:
        print("No entrants in event.")
        return
    
    print("Enter results from 1st to last:")
    for i in range(len(entrants)):
        name = input(f"Position {i+1}: ")
        
        # Add points depending on individual or team event
        if name in individuals:
            individuals[name] += points[i]
        elif name in teams:
            teams[name]["points"] += points[i]

def show_leaderboard():
    print("\n--- Individual Leaderboard ---")
    for name, pts in sorted(individuals.items(), key=lambda x: x[1], reverse=True):
        print(name, "-", pts)

    print("\n--- Team Leaderboard ---")
    for name, data in sorted(teams.items(), key=lambda x: x[1]["points"], reverse=True):
        print(name, "-", data["points"])

# Main menu
while True:
    print("\nMenu")
    print("1 - Add Individuals")
    print("2 - Add Teams")
    print("3 - Add Event")
    print("4 - Add Competitors to Event")
    print("5 - Enter Results")
    print("6 - View Leaderboard")
    print("0 - Exit")

    choice = input("Choose: ")

    if choice == "1": add_individuals()
    elif choice == "2": add_teams()
    elif choice == "3": add_event()
    elif choice == "4": add_to_event()
    elif choice == "5": enter_results()
    elif choice == "6": show_leaderboard()
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid option")

