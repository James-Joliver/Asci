from Classes import Grid, GridSpec, Material

import time

# ==============================================================================
#                           Initialize
# ==============================================================================
# Define Materials
aluminum = Material(name="Aluminum", thermal_conductivity=201)
steel = Material(name="Steel", thermal_conductivity=58)
insulator = Material(name="Insulator", thermal_conductivity=0.0001)
air = Material(name="air", is_convection=True, convection_coef=10)


# Initialize Grid
ROWS = 40
COLUMNS = 40
world_data = GridSpec(rows=ROWS, columns=COLUMNS)
grid = Grid(world_data)


# ==============================================================================
#                           Add Cells
# ==============================================================================
grid.add_cell(1, 1, ROWS, COLUMNS, 50.0, aluminum)  # Fill Grid

# Insulated Central heating
# grid.add_cell(29, 29, ROWS - 29, COLUMNS - 29, 0.0, insulator)  # Insulator Center
grid.add_cell(10, 10, ROWS - 10, COLUMNS - 10, 0.0, steel, 0.001)  # Steel Center

# Diagonal
grid.add_cell(1, COLUMNS, ROWS, COLUMNS, 100.0, aluminum, is_isothermal=True)  # R Wall
grid.add_cell(1, 1, ROWS, 1, 0.0, aluminum, is_isothermal=True)  # L Wall
grid.add_cell(ROWS, 1, ROWS, COLUMNS, 0.0, aluminum, is_isothermal=True)  # Up wall
grid.add_cell(1, 1, 1, COLUMNS, 100.0, aluminum, is_isothermal=True)  # Down wall

# # Convection around outside
# grid.add_cell(1, COLUMNS, ROWS, COLUMNS, 0.0, air)  # Right Wall
# grid.add_cell(1, 1, ROWS, 1, 0.0, air)  # Left Wall
# grid.add_cell(ROWS, 1, ROWS, COLUMNS, 0.0, air)  # Bottom wall
# grid.add_cell(1, 1, 1, COLUMNS, 0.0, air)  # Top wall


# ==============================================================================
#                              Run
# ==============================================================================
DRAW_INTERVAL = 1 / 30
last_draw = time.perf_counter()
update_counter = 0
draw_counter = 0
try:
    while True:
        grid.update_grid()
        now = time.perf_counter()
        update_counter += 1
        if now - last_draw >= DRAW_INTERVAL:
            grid.draw_grid(
                [
                    f"\nupdate counter: {update_counter}   /   draw counter: {draw_counter}",
                    f"\nmax temperature: {grid.max_T:.2f}  /   min temperature: {grid.min_T:.2f}",
                ]
            )
            last_draw = now
            draw_counter += 1

        # print(f"\nupdate counter: {update_counter}   /   draw counter: {draw_counter}")
        # grid.draw_grid()
        # print(
        #     f"\nmax temperature: {grid.max_T:.2f}  /   min temperature: {grid.min_T:.2f}"
        # )
except KeyboardInterrupt:
    print("\nStopped")
