from dataclasses import dataclass

import numpy as np


# TODO: Find a better place to put these two dataclasses
# TODO: Add top and bottom boundaries
# TODO: Add convection
@dataclass
class Material:
    name: str
    thermal_conductivity: float
    # density: float
    # specific_heat: float
    is_isothermal: bool = False


@dataclass
class GridSpec:
    rows: int
    columns: int
    dx: float = 1
    dy: float = 2
    dz: float = 1
    is_transient: bool = False


class standardCell:
    def __init__(self, T_0, material, dimensions, q_dot=0.0):
        self.temperature = T_0
        self.name = material.name
        self.visual = "#"
        self.is_isothermal = material.is_isothermal

        self.k = material.thermal_conductivity
        self.dx = dimensions[0]
        self.dy = dimensions[1]
        self.dz = dimensions[2]

        self.left_G = (self.k * self.dy * self.dz) / self.dx
        self.right_G = (self.k * self.dy * self.dz) / self.dx
        self.up_G = (self.k * self.dx * self.dz) / self.dy
        self.down_G = (self.k * self.dx * self.dz) / self.dy

        self.heat_generation = q_dot * self.dx * self.dy * self.dz

        self.conductivities = np.array([None, None, None, None])

    def update(self, left, right, up, down):

        if self.is_isothermal == True:
            pass
        else:
            temps = np.array(
                [left.temperature, right.temperature, up.temperature, down.temperature]
            )
            left_G = (left.k * self.dy * self.dz) / self.dx
            right_G = (right.k * self.dy * self.dz) / self.dx
            up_G = (up.k * self.dx * self.dz) / self.dy
            down_G = (down.k * self.dx * self.dz) / self.dy

            # self.conductivities = np.array(
            #     [left.right_G, right.left_G, down.up_G, up.down_G]
            # )
            self.conductivities = np.array([right_G, left_G, up_G, down_G])

            conduct_temp_mult = self.conductivities * temps
            self.temperature = (
                conduct_temp_mult.sum() + self.heat_generation
            ) / self.conductivities.sum()

        # Choose Visual
        if self.temperature <= 5:
            self.visual = "."
        elif self.temperature > 5 and self.temperature <= 20:
            self.visual = "-"
        elif self.temperature > 20 and self.temperature <= 35:
            self.visual = ":"
        elif self.temperature > 35 and self.temperature <= 50:
            self.visual = "*"
        elif self.temperature > 50 and self.temperature <= 65:
            self.visual = "o"
        elif self.temperature > 65 and self.temperature <= 80:
            self.visual = "O"
        elif self.temperature > 80 and self.temperature <= 95:
            self.visual = "0"
        elif self.temperature > 95:
            self.visual = "@"


class Grid:
    def __init__(self, world_specs):
        # TODO: I would really like to think of some way to make this account for the
        # boundary in a cleaner way. I really hate how it is right now
        self.row = world_specs.rows + 2
        self.column = world_specs.columns + 2
        self.dimensions = [world_specs.dx, world_specs.dy, world_specs.dz]

        insulator_material = Material(
            name="Perfect Insulator",
            thermal_conductivity=0.0,
        )

        self.grid = [
            [
                standardCell(0.0, insulator_material, dimensions=self.dimensions)
                for _ in range(self.row)
            ]
            for _ in range(self.column)
        ]
        self.grid_visual = [
            [self.grid[column][row].visual for column in range(self.column)]
            for row in range(self.row)
        ]

        # Clear Screen
        print("\033[2J")

    def update_grid(self):
        # Update Each Cell
        for column in range(1, self.column - 1):
            for row in range(1, self.row - 1):
                current = self.grid[column][row]
                left = self.grid[column - 1][row]
                right = self.grid[column + 1][row]
                up = self.grid[column][row - 1]
                down = self.grid[column][row + 1]

                current.update(left, right, up, down)

                # y and x are inversed here because of how the output is formulated
                self.grid_visual[row][column] = current.visual

    def draw_grid(self):
        # Draw Frame
        output = "\033[H" + "\n".join("".join(row) for row in self.grid_visual)
        print(output, end="")
        # TODO: Add cursor functionality so it will output the temperature of any cell that you click on
        print(
            f"\nTemperature: {self.grid[2][49].temperature}   conductivities: {self.grid[2][49].conductivities}"
        )

    def add_cell(self, row1, column1, row2, column2, T_0, material, q_dot=0.0):

        for column in range(column1, column2 + 1):
            for row in range(row1, row2 + 1):
                self.grid[column][row] = standardCell(
                    T_0, material, self.dimensions, q_dot
                )
