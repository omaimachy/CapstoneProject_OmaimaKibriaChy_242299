import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)

plt.figure(figsize=(6, 4))
df['Pclass'].value_counts().plot.pie(autopct='%1.1f%%', startangle=90, colors=['#ff9999','#66b3ff','#99ff99'])
plt.title('Figure 5.2: Proportion of Classes')
plt.ylabel('') 
plt.savefig('pie_chart.png') 
plt.show()
