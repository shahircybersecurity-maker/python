import random
# ● ┌ ─ ┐ │ └ ┘
"┌────────────┐"
"│            │"
"│            │"
"│            │"
"│            │"
"└────────────┘"

dice_faces = {
    1: [
        "┌────────────┐",
        "│            │",
        "│     ●      │",
        "│            │",
        "└────────────┘"
    ],
    2: [
        "┌────────────┐",
        "│   ●        │",
        "│            │",
        "│        ●   │",
        "└────────────┘"
    ],
    3: [
        "┌────────────┐",
        "│   ●        │",
        "│     ●      │",
        "│        ●   │",
        "└────────────┘"
    ],
    4: [
        "┌────────────┐",
        "│   ●    ●   │",
        "│            │",
        "│   ●    ●   │",
        "└────────────┘"
    ],
    5: [
        "┌────────────┐",
        "│   ●    ●   │",   
        "│     ●      │",
        "│   ●    ●   │",
        "└────────────┘"
    ],
    6: [
        "┌────────────┐",
        "│   ●    ●   │",
        "│   ●    ●   │",
        "│   ●    ●   │",
        "└────────────┘"
    ]
}

dice_rolls = []
total_rolls = 0
num_rolls = int(input("Enter the number of rolls: "))

for roll in range(num_rolls):
    roll = random.randint(1, 6)
    dice_rolls.append(roll)
    total_rolls += roll

for line in range(5):
    for roll in dice_rolls:
        print(dice_faces[roll][line], end=" ")
    print()

print("Dice rolls:", dice_rolls)
print("Total rolls:", total_rolls)