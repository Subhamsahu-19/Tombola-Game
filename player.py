import random

# ===============================
# Tambola Game with Early Five & Full House
# ===============================

num_players = int(input("Enter number of players: "))

players = {}

# Generate 15 unique numbers for each player
for i in range(1, num_players + 1):
    ticket = random.sample(range(1, 91), 15)
    players[f"Player {i}"] = ticket

print("\n--- Generated Tickets ---")
for player, ticket in players.items():
    print(player, ":", sorted(ticket))

available_numbers = list(range(1, 91))
random.shuffle(available_numbers)

called_numbers = []

early_five_winner = None
full_house_winner = None

print("\n🎲 Game Starting...")

for number in available_numbers:

    input("\nPress Enter to call next number...")

    print("\nNumber Called:", number)
    called_numbers.append(number)

    # Mark numbers
    for player, ticket in players.items():
        if number in ticket:
            index = ticket.index(number)
            ticket[index] = "X"
            print(player, "matched!")

    # Check winners
    for player, ticket in players.items():
        marked_count = ticket.count("X")

        # Early Five (only first time)
        if marked_count >= 5 and early_five_winner is None:
            early_five_winner = player
            print("\n🎉", player, "wins EARLY FIVE!")

        # Full House
        if marked_count == 15:
            full_house_winner = player
            print("\n🏆", player, "wins FULL HOUSE!")
            break

    if full_house_winner:
        break

print("\n==============================")
print("🎯 GAME OVER")
print("==============================")

print("Numbers Called:", sorted(called_numbers))

if early_five_winner:
    print("Early Five Winner:", early_five_winner)
else:
    print("No Early Five Winner")

if full_house_winner:
    print("Full House Winner:", full_house_winner)
else:
    print("No Full House Winner")
