import seaborn as sns
import matplotlib.pyplot as plt

# Cargar el DataSet 'tips' de Seaborn
tips = sns.load_dataset('tips')
print(tips)

# Creamos el Jointplot
sns.jointplot(data=tips,x='total_bill',y='tip',kind='scatter',marginal_kws=dict(bins=15,fill=True))

# Mostrar el Gráfico
plt.show()

print('''
El comando "kind='scatter'" hace referencia a que el gráfico central va a ser un "scatterplot" ó "Diagrama de 
Dispersión".

El comando "marginal_kws=dict(bins=15,fill=True)" lo que nos dice es que los gráficos marginales van a ser 
histogramas que van a tener 15 bins (oséa el espacio entre cada barra del histograma va a ser de 15) y 
van a estar rellenos con "fill=True".

Este tipo de gráficos es muy poderoso para mostrar la relación entre 2 variables Bivariadas y sus 
distribuciones Univariadas.

En este gráfico entonces lo que podemos intuir es que a medida que aumenta la variable de la cuenta total 
"total_bill", aumenta la cantidad de propina "tip".

Los "Jointplots" tienen 2 partes; un gráfico central que muestra la relación entre 2 variables (en este caso el 
Total de la cuenta y las propinas) y dependiendo del tipo de gráfico (scatter, regresion, KDE, hex, etc) 
podemos observar diferentes aspectos de esta relación, y los histogramas marginales que nos van a mostrar la 
distribución Univariada de cada variable para ver si tenemos outliers ó simetrías y demás.
''')