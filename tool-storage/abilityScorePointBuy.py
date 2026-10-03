EXPLICIT = False

costs = {8:0,9:1,10:2,11:3,12:4,13:5,14:7,15:9}
bonuses = {8:-1,9:-1,10:0,11:0,12:1,13:1,14:2,15:2,16:3,17:3,18:4}
def toBonus(x):
    bonus = bonuses[x]
    return str(bonus) if bonus < 0 else "+"+str(bonus)
@(__import__("functools").cache)
def dp(remaining,points,additional):
    if remaining == 0: return 0,[]
    bestScore = -5
    bestArr = []
    for score,cost in costs.items():
        if cost <= points:
            for i in range(additional+1):
                res,arr = dp(remaining-1,points-cost,additional-i)
                res += bonuses[score+i]
                if res > bestScore:
                    bestArr = arr + [(str(score)+"+"+str(i) if i else str(score)) if EXPLICIT else toBonus(score+i)]
                    bestScore = res

    return bestScore,bestArr
# print(dp(6,27,3))
print("-1","+3",*dp(4,18,1)[1])
print("-1","+4",*dp(4,18,0)[1])
print("-1","+3",*dp(4,20,1)[1])
print(dp(5,27,3))