import seaborn as sns
import matplotlib.pyplot as plt

# Cargar el DataSet 'tips' de Seaborn
tips = sns.load_dataset('tips')
print(tips)

# Creamos el Jointplot con un Regression Plot
sns.jointplot(data=tips,x='total_bill',y='tip',kind='reg')

# Mostrar el Gráfico
plt.show()