from dataclasses import dataclass

from Classes import Grid, Material

# TODO: move my dataclasses to a cleaner location
# Research what standard practice is for this

# TODO: Add an "Expected Range" variable that will define the range that the characters
# Must cover


@dataclass
class GridSpec:
    rows: int
    columns: int
    dx: float = 1
    dy: float = 2
    dz: float = 1
    is_transient: bool = False


aluminum_spec = Material(
    name="Aluminum", thermal_conductivity=1, density=0.0, specific_heat=0.0
)

steel = Material(
    name="steel", thermal_conductivity=1000, density=0.0, specific_heat=0.0
)

insulator = Material(
    name="insulator", thermal_conductivity=0.00001, density=0.0, specific_heat=0.0
)

isothermal_boundary = Material(
    name="Aluminum",
    thermal_conductivity=1,
    density=0.0,
    specific_heat=0.0,
    is_isothermal=True,
)


ROWS = 50
COLUMNS = 100
world_data = GridSpec(rows=ROWS, columns=COLUMNS, dx=1, dy=COLUMNS / ROWS, dz=1)

# Initialize Grid
grid = Grid(world_data)

grid.add_cell(1, 1, ROWS, COLUMNS, 50.0, aluminum_spec)  # Main stuff
grid.add_cell(20, 40, ROWS - 20, COLUMNS - 40, 50.0, steel)  # Steel Center

grid.add_cell(1, COLUMNS, ROWS, COLUMNS, 100.0, isothermal_boundary)  # Right Wall
grid.add_cell(1, 1, ROWS, 1, 0.0, isothermal_boundary)  # Left Wall
grid.add_cell(ROWS, 1, ROWS, COLUMNS, 0.0, isothermal_boundary)  # Bottom wall
grid.add_cell(1, 1, 1, COLUMNS, 100.0, isothermal_boundary)  # Top wall


try:
    while True:
        grid.update_grid()
        grid.draw_grid()
except KeyboardInterrupt:
    print("\nStopped")
