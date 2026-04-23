import pandas as pd

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)


first_class = df[df['Pclass'] == 1]['Fare']

mean_val = first_class.mean()
median_val = first_class.median()
mode_val = first_class.mode()[0]
std_val = first_class.std()

min_val = first_class.min()
max_val = first_class.max()
range_val = max_val - min_val


print(f"Calculated Mean: {mean_val:.2f}")
print(f"Calculated Median: {median_val:.2f}")
print(f"Calculated Mode: {mode_val:.2f}")
print(f"Calculated Standard Deviation: {std_val:.2f}")
print(f"Minimum: {min_val:.2f}")
print(f"Maximum: {max_val:.2f}")
