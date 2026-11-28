AC = 18

allAttacks = [
    {
        "NAME": "20 Dex",
        "HIT_BONUS": 8,
        "ATTACKS": 2,
        "AVERAGE_DAMAGE": 9.5,
        "MOD": "",
    },
    {
        "NAME": "Mounted",
        "HIT_BONUS": 7,
        "ATTACKS": 2,
        "AVERAGE_DAMAGE": 8.5,
        "MOD": "advantage",
    },
    {
        "NAME": "Dueling",
        "HIT_BONUS": 7,
        "ATTACKS": 2,
        "AVERAGE_DAMAGE": 10.5,
        "MOD": "",
    },
]

for [name,hitBonus,attacks,averageDamage,mod] in map(dict.values,allAttacks):
    average = 0
    noHitsChance = 1
    for attack in range(attacks):
        hitChance = 0.0
        for i in range(1,21):
            if mod == "advantage":
                for j in range(1,21):
                    if max(i,j)+hitBonus >= AC:
                        average += averageDamage/400
                        hitChance += 1/400
            elif mod == "disadvantage":
                for j in range(1,21):
                    if min(i,j)+hitBonus >= AC:
                        average += averageDamage/400
                        hitChance += 1/400
            else:
                if i+hitBonus >= AC:
                    average += averageDamage/20
                    hitChance += 1/20
        noHitsChance *= (1-hitChance)
    print(name,f"{average:.2f} {1-noHitsChance:.2f}")