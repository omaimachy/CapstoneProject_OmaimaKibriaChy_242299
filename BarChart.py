import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)

plt.figure(figsize=(6, 4))
sns.countplot(data=df, x='Pclass', palette='magma')
plt.title('Figure 5.1: Passenger Count per Class')
plt.savefig('bar_chart.png')
plt.show()



