import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import linprog

# Données du problème (Chapitre 1)
# Maximiser Z = 8x1 + 5x2
# Sous contraintes :
# 2x1 + x2 <= 100
# x1 + 2x2 <= 80
# x1, x2 >= 0

# Coefficients de la fonction objectif (linprog minimise, donc on prend les négatifs pour maximiser)
c = [-8, -5]

# Matrice des contraintes (<=)
A = [[2, 1],
     [1, 2]]

b = [100, 80]

# Bornes des variables (>=0)
x_bounds = [(0, None), (0, None)]

# Résolution avec linprog (méthode Simplexe par défaut)
result = linprog(c, A_ub=A, b_ub=b, bounds=x_bounds, method='highs')

# Affichage des résultats
if result.success:
    print(" Solution optimale trouvée (Chapitre 1)")
    print(f"  - Quantité de plat A (x1) = {result.x[0]:.2f}")
    print(f"  - Quantité de plat B (x2) = {result.x[1]:.2f}")
    print(f"  - Bénéfice maximal Z = {-result.fun:.2f} €")
else:
    print(" Aucune solution trouvée")

# --- Méthode graphique pour visualisation ---
x1_vals = np.linspace(0, 80, 500)
x2_vals1 = (100 - 2*x1_vals)  # 2x1 + x2 <= 100 => x2 <= 100 - 2x1
x2_vals2 = (80 - x1_vals) / 2  # x1 + 2x2 <= 80 => x2 <= (80 - x1)/2

plt.figure(figsize=(8, 6))
plt.plot(x1_vals, x2_vals1, label=r'$2x_1 + x_2 \leq 100$')
plt.plot(x1_vals, x2_vals2, label=r'$x_1 + 2x_2 \leq 80$')
plt.fill_between(x1_vals, 0, np.minimum(x2_vals1, x2_vals2), alpha=0.3, label='Région réalisable')
plt.xlim(0, 80)
plt.ylim(0, 80)
plt.xlabel('Quantité de plat A (x1)')
plt.ylabel('Quantité de plat B (x2)')
plt.title('Méthode graphique - Chapitre 1')
plt.legend()
plt.grid(True)

# Solution optimale
plt.plot(result.x[0], result.x[1], 'ro', label=f'Optimum ({result.x[0]:.1f}, {result.x[1]:.1f})')
plt.legend()
plt.show()