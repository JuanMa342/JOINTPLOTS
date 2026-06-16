import seaborn as sns
import matplotlib.pyplot as plt

# Cargar el DataSet 'tips' de Seaborn
tips = sns.load_dataset('tips')
print(tips)

# Creamos el Jointplot con un Scatter Plot
sns.jointplot(data=tips,x='total_bill',y='tip',kind='scatter')

# Mostrar el Gráfico
plt.show()