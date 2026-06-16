import seaborn as sns
import matplotlib.pyplot as plt

# Cargar el DataSet 'tips' de Seaborn
tips = sns.load_dataset('tips')
print(tips)

# Creamos el Jointplot con un KDE Plot
sns.jointplot(data=tips,x='total_bill',y='tip',kind='kde')

# Mostrar el Gráfico
plt.show()

print('''
En el gráfico central tenemos la estimación de la Densidad de la Probabilidad de las 2 variables, y las 
Áreas mas oscuras representan las de mayor Densidad; y en los histogramas marginales lo que vemos es la 
distribución Univariada de cada una de las variables ("tip" y "total_bill") y esto nos facilita la observación de la 
forma de esta distribución y vemos también si tenemos presencia de outliers.
''')