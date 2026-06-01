import math
dayup = 1.0
def dayUP(df): 
    dayup = 1.0
    for i in range(365):
        if i % 7 in [5, 0]:
            dayup *= (1 - df)
        else:
            dayup *= (1 + df)
    return dayup

for i in range(10):
    df = 0.001 * i
    x = dayUP(df)
    print("年终值：{:.3f}.".format(x))