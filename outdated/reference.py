
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# --------------------------------
# 1. SPACE AND PARAMETERS
# --------------------------------

x_space = 100
y_space = 100

vertical = 150
horizontal = 150

dt = 0.01

volume_par = 0.5
rep_par = 1
attrac_par = 1

D = 1

dx = x_space / (horizontal - 1)
dy = y_space / (vertical - 1)


# --------------------------------
# 2. INITIAL CELL CONDITIONS
# --------------------------------

def elipse(u, v, a, b):

    x, y = np.ogrid[:vertical, :horizontal]

    c = np.zeros((vertical, horizontal))

    mask = ((x-u)/a)**2 + ((y-v)/b)**2 < 1

    c[mask] = 1

    return c


# Generate a grape-like arrangement

cells = []

rows = [3, 4, 5, 4, 3]

spacing_x = 13
spacing_y = 12

center_x = 75
center_y = 75

for i, number in enumerate(rows):

    for j in range(number):

        u = center_x + (i - 2)*spacing_y

        v = center_y + (j - (number-1)/2)*spacing_x

        cells.append(elipse(u, v, 7, 7))


# Store initial volumes

i_cell_volume = [np.sum(cell) for cell in cells]


# --------------------------------
# 3. PHASE-FIELD FUNCTIONS
# --------------------------------

def h(c):
    return c**2 * (3 - 2*c)


def laplacian(c):

    return (
        (np.roll(c, -1, axis=1)
         + np.roll(c, 1, axis=1)
         - 2*c) / dx**2

        +

        (np.roll(c, -1, axis=0)
         + np.roll(c, 1, axis=0)
         - 2*c) / dy**2
    )


# --------------------------------
# 4. EVOLUTION OF ALL CELLS
# --------------------------------

def difuse_step_all(cells, i_cell_volume):

    new_cells = []

    # Calculate the combined contribution of all cells
    all_cells_matrix = sum(h(cell) for cell in cells)

    for cell_index, c in enumerate(cells):

        # Contribution of all the OTHER cells
        other_cells = all_cells_matrix - h(c)

        # Individual terms

        diffusion = D * laplacian(c)

        reaction = c*(1-c)*(c-0.5)

        volume = (
            volume_par * c*(1-c)
            * (np.sum(c)-i_cell_volume[cell_index])
        )

        repulsion = (
            -rep_par * c*(1-c)*h(other_cells)
        )

        attraction = (
            attrac_par * c*(1-c)*laplacian(h(other_cells))
        )

        # Euler update

        new_c = (
            c
            + dt*diffusion
            + dt*reaction
            - dt*volume
            + dt*repulsion
            + dt*attraction
        )

        new_cells.append(new_c)

    return new_cells


# --------------------------------
# 5. ITERATIONS
# --------------------------------

def difuse_iter_all(cells, i_cell_volume, iterations):

    for i in range(iterations):

        cells = difuse_step_all(cells, i_cell_volume)

    return cells


# --------------------------------
# 6. ANIMATION
# --------------------------------

fig, ax = plt.subplots()

matrix = np.sum(cells, axis=0)

im = ax.imshow(
    matrix,
    cmap="viridis",
    origin="lower",
    vmin=0,
    vmax=1.5
)

ax.set_xlabel("x")
ax.set_ylabel("y")

ax.set_title("Multicellular phase-field model")

plt.colorbar(im, ax=ax, label="Combined phase field")


def update(frame):

    global cells

    cells = difuse_iter_all(cells, i_cell_volume, 5)

    matrix = np.sum(cells, axis=0)

    im.set_data(matrix)

    return [im]


ani = FuncAnimation(
    fig,
    update,
    frames=600,
    interval=30,
    blit=True
)

plt.show()
