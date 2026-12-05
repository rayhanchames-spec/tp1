print("Bonjour à tous les biologistes!")

import numpy as np
import matplotlib.pyplot as plt

# Les données
heures = np.array([0, 1, 2, 3, 4, 5])
cellules = np.array([100, 150, 210, 300, 430, 600])

# Calcul de la croissance moyenne
croissance_moyenne = np.mean(np.diff(cellules))
print("Croissance moyenne:", croissance_moyenne)

# Tracer le graphique
plt.plot(heures, cellules, marker='o', color='green')

plt.title("Croissance cellulaire au fil du temps")
plt.xlabel("Temps (heures)")
plt.ylabel("Nombre de cellules")

plt.grid(True)
plt.show()