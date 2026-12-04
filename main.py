import time

from Classes import Grid, GridSpec, Material, Probe

# ==============================================================================
#                           Initialize
# ==============================================================================
# Define Materials
aluminum = Material(name="Aluminum", thermal_conductivity=201)
steel = Material(name="Steel", thermal_conductivity=58)
insulator = Material(name="Insulator", thermal_conductivity=0.0001)
air = Material(name="air", is_convection=True, convection_coef=10)


# Initialize Grid
ROWS = 60
COLUMNS = 60
world_data = GridSpec(rows=ROWS, columns=COLUMNS)
grid = Grid(world_data)

# Create Probes
probes = [
    Probe("Probe1", 10, 20, "11"),
    Probe("Probe2", 30, 10, "22"),
    Probe("Probe3", 25, 25, "33"),
]


# ==============================================================================
#                           Add Cells
# ==============================================================================
grid.add_cell(1, 1, ROWS, COLUMNS, 50.0, aluminum)  # Fill Grid

# Insulated Central heating
# grid.add_cell(9, 9, ROWS - 9, COLUMNS - 9, 0.0, insulator)  # Insulator Center
grid.add_cell(10, 10, ROWS - 10, COLUMNS - 10, 0.0, steel, 0.0)  # Steel Center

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
start_time = time.perf_counter()
last_draw = start_time
try:
    while grid.is_converged == False:
        grid.update_grid()

        now = time.perf_counter()
        if now - last_draw >= DRAW_INTERVAL:
            grid.draw_grid(
                [
                    f"max temperature: {grid.max_T:.2f}  /   min temperature: {grid.min_T:.2f}",
                ],
                probes,
            )
            last_draw = now

    final_time = time.perf_counter() - start_time
    grid.draw_grid(
        [
            f"max temperature: {grid.max_T:.2f}  /   min temperature: {grid.min_T:.2f}",
            f"Converged! ({(final_time):.3f}s run time)",
        ],
        probes,
    )
except KeyboardInterrupt:
    print("\nStopped")
