from dataclasses import dataclass

import numpy as np


@dataclass
class Material:
    name: str
    thermal_conductivity: float
    density: float
    specific_heat: float
    is_isothermal: bool = False


class standardCell:
    def __init__(self, T_0, material, dimensions, q_dot=0.0):
        self.temperature = T_0
        self.name = material.name
        self.k = material.thermal_conductivity
        self.visual = "#"
        self.is_isothermal = material.is_isothermal

        dx = dimensions[0]
        dy = dimensions[1]
        dz = dimensions[2]

        g_left = (self.k * dy * dz) / dx
        g_right = (self.k * dy * dz) / dx
        g_up = (self.k * dx * dz) / dy
        g_down = (self.k * dx * dz) / dy

        self.conductivities = np.array([g_left, g_right, g_up, g_down])
        self.heat_generation = q_dot * dx * dy * dz

    def update(self, left, right, up, down):

        if self.is_isothermal == True:
            pass
        else:
            temps = np.array(
                [left.temperature, right.temperature, up.temperature, down.temperature]
            )

            conduct_temp_mult = self.conductivities * temps
            self.temperature = (
                conduct_temp_mult.sum() + self.heat_generation
            ) / self.conductivities.sum()

        # Choose Visual
        if self.temperature <= 15:
            self.visual = "."
        elif self.temperature > 15 and self.temperature <= 30:
            self.visual = "-"
        elif self.temperature > 30 and self.temperature <= 45:
            self.visual = ":"
        elif self.temperature > 45 and self.temperature <= 60:
            self.visual = "*"
        elif self.temperature > 60 and self.temperature <= 75:
            self.visual = "o"
        elif self.temperature > 75 and self.temperature <= 90:
            self.visual = "O"
        elif self.temperature > 90:
            self.visual = "0"


class Grid:
    def __init__(self, world_specs):
        # TODO: Change all of this logic to make everything row, column format instead of x, y
        self.row = world_specs.rows + 2
        self.column = world_specs.columns + 2
        self.dimensions = [world_specs.dx, world_specs.dy, world_specs.dz]

        insulator_material = Material(
            name="Perfect Insulator",
            thermal_conductivity=0.0,
            density=0.0,
            specific_heat=0.0,
        )

        self.grid = [
            [
                standardCell(0.0, insulator_material, dimensions=self.dimensions)
                for y in range(self.row)
            ]
            for x in range(self.column)
        ]
        self.grid_visual = [
            [self.grid[x][y].visual for x in range(self.column)]
            for y in range(self.row)
        ]

        # Clear Screen
        print("\033[2J")

    def update_grid(self):
        # Update Each Cell
        for x in range(1, self.column - 1):
            for y in range(1, self.row - 1):
                current = self.grid[x][y]
                left = self.grid[x - 1][y]
                right = self.grid[x + 1][y]
                up = self.grid[x][y - 1]
                down = self.grid[x][y + 1]

                current.update(left, right, up, down)

                # y and x are inversed here because of how the output is formulated
                self.grid_visual[y][x] = current.visual

    def draw_grid(self):
        # Draw Frame
        output = "\033[H" + "\n".join("".join(row) for row in self.grid_visual)
        print(output, end="")
        print(f"Temperature: {self.grid[1][49].temperature}")
        print(f"conductivities: {self.grid[1][49].conductivities}")

    def add_cell(self, row1, column1, row2, column2, T_0, material, q_dot=0.0):

        for column in range(column1, column2 + 1):
            for row in range(row1, row2 + 1):
                self.grid[column][row] = standardCell(
                    T_0, material, self.dimensions, q_dot
                )
