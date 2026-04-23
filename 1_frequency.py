import pandas as pd

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)

freq = df['Pclass'].value_counts().sort_index().reset_index()
freq.columns = ['Pclass', 'Frequency']


freq['Relative Freq %'] = (freq['Frequency'] / len(df) * 100).round(2)
freq['Cum Freq'] = freq['Frequency'].cumsum()
freq['Cum Rel Freq %'] = freq['Relative Freq %'].cumsum()

total_row = pd.DataFrame({
    'Pclass': ['TOTAL'],
    'Frequency': [freq['Frequency'].sum()],
    'Relative Freq %': [freq['Relative Freq %'].sum().round(0)],
    'Cum Freq': [freq['Cum Freq'].iloc[-1]],
    'Cum Rel Freq %': [freq['Cum Rel Freq %'].iloc[-1]]
})

final_table = pd.concat([freq, total_row], ignore_index=True)

print(final_table.to_string(index=False))