def study(total_days, rest_every=None):
    ability = 1.0
    day_in_cycle = 0   

    for day in range(1, total_days + 1):
        if rest_every is not None and day % rest_every == 0:
            day_in_cycle = 0
            continue

        day_in_cycle += 1

        if 4 <= day_in_cycle <= 7:
            ability *= 1.01

        if day_in_cycle == 7:
            day_in_cycle = 0

    return ability


a1 = study(365)
a2 = study(365, 10)
a3 = study(365, 15)

print(a1, a2, a3)