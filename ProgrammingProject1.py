totalWind = []
totalRain = []
days = 0
data = input()

while data != "-1":
    rain, wind = map(float, data.split())
    totalRain.append(rain)
    totalWind.append(wind)
    days += 1
    data = input()

averageRain = round(sum(totalRain) / len(totalRain), 1)
averageWind = sum(totalWind) / len(totalWind)
weatherSeverity = (averageRain*10)+ averageWind
print(f"The average rain is {averageRain} inches")
print(f"The average wind is {averageWind} mph")
print(f"The weather severity for these {days} readings is: {weatherSeverity}")