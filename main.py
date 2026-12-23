import os

LINE = (
    "Golden soft plain bun; sizzle thin 45g beef patty 60s/side, salt+pepper, "
    "melt American cheese slice atop; 2 pickles, 1tsp diced onion, "
    "ketchup+mustard; eat hot."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
