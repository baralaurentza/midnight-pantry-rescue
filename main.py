import os

# Midnight Pantry Rescue: recipe card, 600-950 chars.
#
# Craft notes, from the chef-assistant skill:
# - Feasibility first: leftover rice, one egg, frozen
#   peas, garlic, soy sauce and chili oil are things
#   a real fridge actually holds at midnight, and
#   every swap named is another pantry staple.
# - Flavor architecture in one pan: salt and umami
#   from soy, fat from oil and egg yolk, heat from
#   chili, sweetness from peas, acid from a squeeze
#   of lemon or vinegar if the fridge offers one.
# - Cold day-old rice fries crisp instead of steaming
#   into porridge; pressing it flat and leaving it
#   alone is the whole technique, so the card says
#   exactly that with a time and a sensory cue.
# - Egg goes in last, off the fiercest heat, so it
#   stays glossy instead of turning into rubber
#   confetti scattered through the rice.
# - Steps are numbered, quantities are spoon-and-cup
#   honest, and the card fits the length gate with
#   margin instead of padding to the cap.

CARD = (
    "Midnight Crispy Rice & Egg (serves 1, 10 min). You need: "
    "1.5 cups cold leftover rice, 1 egg, 1/2 cup frozen peas, "
    "1 garlic clove or 1/2 tsp garlic powder, 1 tbsp oil, "
    "2 tsp soy sauce, chili oil or flakes, black pepper. "
    "1) Heat oil in a nonstick pan on medium-high; add garlic "
    "30 seconds until fragrant, not brown. 2) Add rice, press "
    "flat with a spatula, and leave it alone 3 minutes until "
    "the bottom crackles and turns golden at the edges. "
    "3) Scatter peas, flip in sections, press again 2 minutes. "
    "4) Push rice aside, crack in the egg, scramble softly, "
    "then fold through. 5) Soy sauce around the pan edge so it "
    "sizzles, pepper, chili oil on top. Eat straight from a "
    "warm bowl; a squeeze of lemon or vinegar wakes it up."
)


# Revision: 719 chars, inside 600-950; acid finish kept
# optional so the card stays feasible with bare staples.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CARD)


main()
