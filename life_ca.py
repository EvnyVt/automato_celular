import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation


GRID_SIZE = 60                        
INITIAL_DENSITY = 0.4   
GENERATIONS = 200       


def initialize_grid(size, density):
    grid = np.random.rand(size, size) < density
    return grid.astype(int)


def update(grid):
    new_grid = grid.copy()

    for i in range(grid.shape[0]):
        for j in range(grid.shape[1]):
            total = (
                grid[i, (j-1)%grid.shape[1]] +
                grid[i, (j+1)%grid.shape[1]] +
                grid[(i-1)%grid.shape[0], j] +
                grid[(i+1)%grid.shape[0], j] +
                grid[(i-1)%grid.shape[0], (j-1)%grid.shape[1]] +
                grid[(i-1)%grid.shape[0], (j+1)%grid.shape[1]] +
                grid[(i+1)%grid.shape[0], (j-1)%grid.shape[1]] +
                grid[(i+1)%grid.shape[0], (j+1)%grid.shape[1]]
            )

            if grid[i, j] == 1:
                if total < 2 or total > 3:
                    new_grid[i, j] = 0
            else:
                if total == 3:
                    new_grid[i, j] = 1

    return new_grid


grid = initialize_grid(GRID_SIZE, INITIAL_DENSITY)

fig, ax = plt.subplots()
img = ax.imshow(grid, cmap="binary")
ax.set_title("Autômato Celular Binário 2D - Jogo da Vida")

density_history = []

def animate(frame):
    global grid
    grid = update(grid)
    img.set_data(grid)
    density = np.sum(grid) / (GRID_SIZE * GRID_SIZE)
    density_history.append(density)
    return img,

ani = animation.FuncAnimation(
    fig, animate, frames=GENERATIONS, interval=100
)

plt.show()


plt.figure()
plt.plot(density_history)
plt.xlabel("Geração")
plt.ylabel("Densidade de Células Vivas")
plt.title("Evolução da Densidade ao Longo do Tempo")
plt.show()
