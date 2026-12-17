# 51. Six on the berries

**Seen** by the user in `20261217-120843`: "no retasking onto berries". From 7:30 to 8:00 one villager was on food and 15 or 16 on wood; at 10:00 two picked berries, with 20 food in the bank. At 13:00 she had 22
villagers, he 27.

**Why:** the plan after the click is 12 on wood, 2 on gold, 5 on food. The order at the click sent 8 people to the wood, others followed by themselves, and the rule that sends them back to the berries was off: it needs
`food-floor`, which failed its pass mark in [experiment 21](021-feudal-food.md) with 7 (2 more villagers, 3 fewer soldiers at 16 minutes).

**Change:** `food-floor 6`. That takes one from the planned wood, not two, and the berries get the people the plan already gave them.

**Pass mark** on map 2013: five or more on food within 30 seconds of the click and all the way to 12:00, and at 13:00 no fewer villagers than he has, with the first four archers no later than 13:21.

## Result

Not played yet. If soldiers come later, as in experiment 21, it goes off again.
