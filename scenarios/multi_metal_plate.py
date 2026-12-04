import time

from materials import aluminum, steel
from sim_core import Grid, GridSpec, Probe


def main() -> None:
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
