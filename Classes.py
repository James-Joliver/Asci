from dataclasses import dataclass, field


@dataclass
class Probe:
    name: str
    row: int
    column: int
    visual: str = "@@"  # Make sure this is two characters to maintain propper spacing


@dataclass
class Material:
    name: str
    thermal_conductivity: float | None = None
    is_convection: bool = False
    convection_coef: float | None = None


insulator_material = Material(
    name="Perfect Insulator",
    thermal_conductivity=0.0,
)


@dataclass
class GridSpec:
    rows: int
    columns: int
    dx: float = 1
    dy: float = 1
    dz: float = 1
    convergence_threshold: float = 0.05
    above_material: Material = field(default_factory=lambda: insulator_material)
    below_material: Material = field(default_factory=lambda: insulator_material)


class standardCell:
    def __init__(self, T_0, material, dimensions, q_dot=0.0, is_isothermal=False):
        self.temperature = T_0
        self.name = material.name
        self.visual = "##"
        self.is_isothermal = is_isothermal

        dx = dimensions[0]
        dy = dimensions[1]
        dz = dimensions[2]

        if material.is_convection == True:
            conv_coef = material.convection_coef
            self.left_G = conv_coef * dy * dz
            self.right_G = conv_coef * dy * dz
            self.up_G = conv_coef * dx * dz
            self.down_G = conv_coef * dx * dz
        else:
            k = material.thermal_conductivity
            self.left_G = (k * dy * dz) / dx
            self.right_G = (k * dy * dz) / dx
            self.up_G = (k * dx * dz) / dy
            self.down_G = (k * dx * dz) / dy

        self.heat_generation = q_dot * dx * dy * dz

    def update(self, left, right, up, down):

        if self.is_isothermal == True:
            pass
        else:
            conduct_temp_mult = (
                left.right_G * left.temperature
                + right.left_G * right.temperature
                + up.down_G * up.temperature
                + down.up_G * down.temperature
            )

            conductivities_sum = left.right_G + right.left_G + up.down_G + down.up_G

            self.temperature = (
                conduct_temp_mult + self.heat_generation
            ) / conductivities_sum


class Grid:
    def __init__(self, world_specs):

        self.row = world_specs.rows + 2
        self.column = world_specs.columns + 2
        self.dimensions = [world_specs.dx, world_specs.dy, world_specs.dz]
        self.max_T = 0
        self.min_T = 0
        self.convergence_threshold = world_specs.convergence_threshold
        self.is_converged = False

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
        diff_sum = 0.0

        for column in range(1, self.column - 1):
            for row in range(1, self.row - 1):
                current = self.grid[column][row]
                T_p = current.temperature
                left = self.grid[column - 1][row]
                right = self.grid[column + 1][row]
                up = self.grid[column][row - 1]
                down = self.grid[column][row + 1]

                current.update(left, right, up, down)
                diff_sum += abs(T_p - current.temperature)

        if diff_sum <= self.convergence_threshold:
            self.is_converged = True

    def draw_grid(self, other_print=None, probes=None):

        # generate grid_visual
        for column in range(1, self.column - 1):
            for row in range(1, self.row - 1):
                self.max_T = max(self.grid[column][row].temperature, self.max_T)
                self.min_T = min(self.grid[column][row].temperature, self.min_T)

        step = (self.max_T - self.min_T) / 10

        # TODO: There has got to be a cleaner way to handle this logic, this is gross
        for column in range(1, self.column - 1):
            for row in range(1, self.row - 1):
                if len(probes) != 0:
                    for probe in probes:
                        if column == probe.column and row == probe.row:
                            self.grid_visual[row][column] = probe.visual
                            break
                        else:
                            self.grid_visual[row][column] = self._choose_visual(
                                self.grid[column][row].temperature, step
                            )

                else:
                    self.grid_visual[row][column] = self._choose_visual(
                        self.grid[column][row].temperature, step
                    )

        # Draw Frame
        probe_print = ""
        for probe in probes:
            probe_print = (
                probe_print
                + "\n"
                + f"{probe.name} at Row {probe.row} Column {probe.column} temperature: {self.grid[probe.column][probe.row].temperature:.3f}"
            )

        other_print_full = ""
        for string in other_print:
            other_print_full = other_print_full + "\n" + string

        output = (
            "\033[H"
            + "\n".join("".join(row) for row in self.grid_visual)
            + probe_print
            + other_print_full
        )

        print(output, end="")

    def _choose_visual(self, temp, step):
        if step <= 0.05:
            return ".."
        if temp <= self.min_T + step:
            return "__"
        elif temp > self.min_T + step and temp <= self.min_T + step * 2:
            return ".."
        elif temp > self.min_T + step * 2 and temp <= self.min_T + step * 3:
            return ",,"
        elif temp > self.min_T + step * 3 and temp <= self.min_T + step * 4:
            return "▁▁"
        elif temp > self.min_T + step * 4 and temp <= self.min_T + step * 5:
            return "▂▂"
        elif temp > self.min_T + step * 5 and temp <= self.min_T + step * 6:
            return "▃▃"
        elif temp > self.min_T + step * 6 and temp <= self.min_T + step * 7:
            return "▄▄"
        elif temp > self.min_T + step * 7 and temp <= self.min_T + step * 8:
            return "▅▅"
        elif temp > self.min_T + step * 8 and temp <= self.min_T + step * 9:
            return "▆▆"
        elif temp > self.min_T + step * 9:
            return "██"

        return "##"

    def add_cell(
        self,
        row1,
        column1,
        row2,
        column2,
        T_0,
        material,
        q_dot=0.0,
        is_isothermal=False,
    ):

        for column in range(column1, column2 + 1):
            for row in range(row1, row2 + 1):
                self.grid[column][row] = standardCell(
                    T_0, material, self.dimensions, q_dot, is_isothermal
                )
