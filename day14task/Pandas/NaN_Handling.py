
import pandas as pd

cities = {
    "Delhi": 2000000,
    "Mumbai": 3000000,
    "Chennai": 1500000
}

city_names = ["Delhi", "Chennai", "Bangalore"]

S = pd.Series(cities, index=city_names)

print("City Population:")
print(S)

print("Missing Values:")
print(S[S.isna()])
