AC = 16
HIT_BONUS = 8
DAMAGE_STRING = "1d4+5 + 1d6"
ATTACKS = 1
MOD = "advantage"

AC = 16
HIT_BONUS = 7
ATTACKS = 2
DAMAGE_STRING = "1d8+4"
MOD = ""

SIMS = 100000


from random import randint
from re import findall
roll = lambda num,sides: sum(randint(1,sides) for i in range(num))
def evaluateLiteral(literal):
    for i in findall(r"\d+d\d+",literal):
        literal = literal.replace(i,str(roll(*map(int,i.split("d")))),count=1)
    return eval(literal)
total = 0
for _ in range(SIMS):
    for _ in range(ATTACKS):
        if HIT_BONUS+randint(1,20) >= AC and (MOD != "disadvantage" or HIT_BONUS+randint(1,20) >= AC) or (MOD == "advantage" and HIT_BONUS+randint(1,20) >= AC):
            total += evaluateLiteral(DAMAGE_STRING)
print(total/SIMS)