from materials import aluminum, steel
from sim_core import Grid, GridSpec, Probe


def setup() -> None:
    ROWS = 50
    COLUMNS = 50
    world_data = GridSpec(rows=ROWS, columns=COLUMNS)
    grid = Grid(world_data)

    # Create Probes
    probes = [Probe("Probe_1", 25, 25, "11")]

    # ==============================================================================
    #                           Add Cells
    # ==============================================================================
    grid.add_cell(1, 1, ROWS, COLUMNS, 0.0, aluminum)  # Fill Grid
    grid.add_cell(15, 15, ROWS - 15, COLUMNS - 15, 0.0, steel)  # Steel Center

    # Diagonal
    grid.add_cell(
        1, COLUMNS, ROWS, COLUMNS, 100.0, aluminum, is_isothermal=True
    )  # R Wall
    grid.add_cell(1, 1, ROWS, 1, 0.0, aluminum, is_isothermal=True)  # L Wall
    grid.add_cell(ROWS, 1, ROWS, COLUMNS, 0.0, aluminum, is_isothermal=True)  # Up wall
    grid.add_cell(1, 1, 1, COLUMNS, 100.0, aluminum, is_isothermal=True)  # Down wall

    return grid, probes
