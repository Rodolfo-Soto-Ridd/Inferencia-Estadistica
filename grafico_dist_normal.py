import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

def plot_normal_cdf(z):
    x = np.linspace(-4, 4, 1000)  # Rango para distribución standard normal 
    y = norm.pdf(x, 0, 1)         # PDF valores
    cdf = norm.cdf(z)             # P(X ≤ z)
    
    plt.figure(figsize=(8, 4))
    plt.plot(x, y, 'b-', lw=2, label='Standard Normal PDF')
    
    # Rellenar area 
    x_fill = np.linspace(-4, z, 100)
    y_fill = norm.pdf(x_fill, 0, 1)
    plt.fill_between(x_fill, y_fill, color='skyblue', alpha=0.5, label=f'P(X ≤ {z}) = {cdf:.4f}')
    
    # Linea vertical para Z
    print(y[x>z][0])
    plt.plot([z,z], [0,y[x>z][0]], color='red', linestyle='--', label=f'z = {z}')
    plt.text(z-0.1,0.25*y[x>z][0],f'z = {z}',rotation=90,fontsize=14)
    plt.text(-4.5,-0.05,f'-∞')
    plt.text(4.5,-0.05,f'∞')

    plt.title(f'Standard Normal Distribution: P(X ≤ {z})')
    plt.xlabel('Z')
    plt.ylabel('Density')
    plt.legend()
    plt.grid(True)
    plt.show()

# Ejemplo de uso:
plot_normal_cdf(-1.25)  # valor de z
