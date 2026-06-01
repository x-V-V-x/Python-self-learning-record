import math
result = [math.sin(2*math.pi), math.floor(-2.5), math.ceil(3.5+math.floor(-2.5)),
          round(math.fabs(-2.5)), math.sqrt(math.pow(2,4)), math.log(math.e),
          math.gcd(12,9), math.fmod(36,5)]
for r in result:
    print(r)