from functools import cache
@cache
def dp(s,f):
    if s > 2: return 1
    elif f > 2: return 0
    total = 0
    total += 1
    total += 10*dp(s+1,f)
    total += 8*dp(s,f+1)
    total += dp(s,f+2)
    return total/20
print(dp())