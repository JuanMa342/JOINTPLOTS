import seaborn as sns
import matplotlib.pyplot as plt

# Cargar el DataSet 'tips' de Seaborn
tips = sns.load_dataset('tips')
print(tips)

# Creamos el Jointplot con un Hexagonal Plot
sns.jointplot(data=tips,x='total_bill',y='tip',kind='hex')

# Mostrar el Gráfico
plt.show()

print('''
En el gráfico central lo que vemos es la Densidad de Puntos de Datos en el espacio X,Y utilizando 
hexágonos, y los colores oscuros nos van a indicar que hay una mayor Densidad de Puntos; y en los Histogramas
Marginales vemos la distribución Univariada de cada una de las variables.
''')