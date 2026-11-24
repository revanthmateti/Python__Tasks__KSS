import pandas as pd

S1 = pd.Series([10, 20, 30], index=["a", "b", "c"])

S2 = pd.Series([5, 15, 25], index=["b", "c", "d"])

print("Addition of Series:")
result = S1 + S2
print(result)

print("\nFinal Result after Replacing NaN:")
final_result = result.fillna(0)
print(final_result)
