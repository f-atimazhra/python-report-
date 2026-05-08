import numpy as np
from scipy.optimize import linprog

# =========================================================
# PROBLÈME : OPTIMISATION RESTAURANT (4 PLATS)
# =========================================================

# Fonction objectif (max Z → on met signe -)
c = [-8, -12, -10, -6]

# Contraintes (ressources + limites de production)
A_ub = [
    [2, 3, 2, 1],     # temps cuisson
    [1, 2, 1.5, 1],   # matière première
    [1, 2, 1.5, 0.5], # main-d'œuvre
    [1, 0, 0, 0],     # x1 <= 50
    [0, 1, 0, 0],     # x2 <= 50
    [0, 0, 1, 0],     # x3 <= 50
    [0, 0, 0, 1]      # x4 <= 50
]

b_ub = [200, 150, 120, 50, 50, 50, 50]

# Bornes
bounds = [(0, None)] * 4

# =========================================================
# RÉSOLUTION (méthode moderne HIGHs)
# =========================================================
result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')

# =========================================================
# AFFICHAGE DES RÉSULTATS
# =========================================================
if result.success:
    print("\n Solution optimale trouvée (Chapitre 2)")
    print(f"  - Plat A (x1) = {result.x[0]:.2f}")
    print(f"  - Plat B (x2) = {result.x[1]:.2f}")
    print(f"  - Plat C (x3) = {result.x[2]:.2f}")
    print(f"  - Plat D (x4) = {result.x[3]:.2f}")
    print(f"  - Profit maximal Z = {-result.fun:.2f}")
else:
    print(" Aucune solution trouvée")

# =========================================================
# ANALYSE SIMPLE DES CONTRAINTES (REMPLACEMENT DU DUAL)
# =========================================================
print("\n Analyse des contraintes :")

for i, (a, b) in enumerate(zip(A_ub, b_ub)):
    used = sum(a[j] * result.x[j] for j in range(4))
    print(f"Contrainte {i+1}: {used:.2f} / {b}")

    if abs(used - b) < 1e-4:
        print("   CONTRAINTE SATURÉE (ressource critique)")

# =========================================================
# INTERPRÉTATION
# =========================================================
print("\n Interprétation :")
print("- Les contraintes saturées représentent les ressources critiques")
print("- Plus une contrainte est saturée, plus elle limite le profit")
print("- Les variables optimales montrent la meilleure production")
