# ZIP..
#USING 'IN' WITH ZIP() ALLOWS YOU TO ITERATE OVER TWO OR MORE LISTS AT THE SAME TIME, PAIRING ELEMENTS FROM EACH LIST TOGETHER IN TUPLES.
names = ["Alice", "Bob", "Charlie"]
scores = [90, 85, 88]
for name, score in zip(names, scores):
    print(f"{name}: {score}")
    # Outputs:
    # Alice: 90
    # Bob: 85
    # Charlie: 88


# -------------------------------------------------------------------------------------------------------------
# for name, score in (names, scores):
#     print(f"{name}: {score}")
    
    
#❓ WHY DOESN’T PYTHON UNDERSTAND (NAMES, SCORES) THE WAY YOU WANT?
# BECAUSE (NAMES, SCORES) IS JUST A REGULAR TUPLE WITH 2 LISTS INSIDE
# → PYTHON SEES IT AS: (["ALICE", "BOB", "CHARLIE"], [90, 85, 88])
# IT’S NOT SMART — IT’S JUST DATA — NO AUTO-MATCHING IS DONE

# PYTHON DOESN'T ASSUME:
# "OH MAYBE HE WANTS ONE FROM THE FIRST LIST AND ONE FROM THE SECOND..."
# ❌ BECAUSE THAT WOULD REQUIRE GUESSING — PYTHON AVOIDS GUESSING
# ✅ PYTHON FOLLOWS CLEAR INSTRUCTIONS ONLY — FOR SAFETY & CLARITY

# ✅ zip(NAMES, SCORES) WORKS BECAUSE:
# zip() IS A SPECIAL FUNCTION — DESIGNED TO PAIR LISTS TOGETHER
# zip() CREATES PAIRS LIKE: [("ALICE", 90), ("BOB", 85), ("CHARLIE", 88)]

# SO WITH zip(), PYTHON SAYS:
# "AH! YOU TOLD ME CLEARLY WHAT TO DO — NOW I’LL GIVE YOU ONE PAIR AT A TIME"