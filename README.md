
## General Overview of Project

This is a Heat Transfer simulation that can generate visuals of two dimensional steady state temperature distributions. It can simulate heat generation, multiple different materials across the plate with varying thermal conductivity, and can simulate very basic convective boundary conditions.

In order to run a scenario use the command

```shell
python run.py <scenario file>
```

## Theory

The plate is split into an $R$ by $C$ grid of cells. It is known that under steady state conditions the net heat rate across the entire cell must be zero (or else it wouldn't be steady state). So:
$$
 \dot{Q}_{left}+\dot{Q}_{right}+\dot{Q}_{up}+\dot{Q}_{down}+\dot{Q}_{gen}=0
$$
with left, right, up, and down meaning each of the sides of the cells. We can define each of these heat rates with Fourier's law, and for our case defining finite distances:
$$
 \dot{Q}=-kA\frac{d{T}}{dx}\quad \rightarrow \quad \dot{Q}=\frac{kA}{L}(T_{other}-T)
$$
If we notice that $\frac{kA}{L}$ is a constant for each cell, we can then define it all together as the *Conductance* of the cell each cell. They are defined by the area and distance between each cell. I want to make this a variable that can be changed in the simulation so I will explicitly define this as:
$$
  G_{right}=\frac{k_{right}(dydz)}{dx}\quad G_{left}=\frac{k_{left}(dydz)}{dx}\quad G_{up}=\frac{k_{up}(dxdz)}{dy}\quad G_{down}=\frac{k_{down}(dxdz)}{dy}
$$
With this in mind we can define the heat rate for each side of a cell as:
$$
 \dot{Q}_{right}=G_{right}(T_{right}-T)\quad \dot{Q}_{right}=G_{left}(T_{left}-T)\quad \\\dot{Q}_{up}=G_{up}(T_{up}-T)\quad \dot{Q}_{down}=G_{down}(T_{down}-T)
$$
The heat generated is just defined by volumetric heat generation rate so: $\dot{Q}_{gen}=\dot{q}(dx\,dy\,dz)$. Plugging all of this back into the original sum we get:
$$
\left(\sum_f G_f T_f\right) - T \left(\sum_f G_f\right) + \dot{q}\,dx\,dy \,dz= 0\quad\text{Where}\;f=\{left,\,right,\,up,
\,down\}
$$
Solving for $T$ nets the following:
$$
 \boxed{T = \frac{\left(\sum_f G_f T_f\right) + \dot{q}(\,dx\,dy\,dz)}{\sum_f G_f}}
$$

In practice this means that on each update call, every cell is given the conductance and temperature of its neighbors. These are all plugged into this equation to solve for its own temperature to then be used on future iterations.

##### Note on the convection condition

for convection conductance is simply defined as:
$$
 G=hA
$$
and so each convection cell simply passes its $T_{\infty}$ and that calculated conductance and it just gets implemented into the equation like anything else. It is best to maintain conduction boundaries as isothermal as I honestly have not thought about how it's temperature would change.

## Setting Up a Scenario

The basic structure of a scenario file is as follows:

```python
from materials import example_material # list all of the wanted materials
from sim_core import Grid, GridSpec, Probe

def setup() -> None:
 # Initialize Grid
    ROWS = ___
    COLUMNS = ___
    world_data = GridSpec(rows=ROWS, columns=COLUMNS)
    grid = Grid(world_data)

    # Create Probes
    probes = []

    # Add Cells
    grid.add_cell(row1, column1, row1, column1, T_0, example_material)

    return grid, probes
```

#### GridSpec

The GridSpec class is defined as:

```python
@dataclass
class GridSpec:
    rows: int
    columns: int
    dx: float = 1
    dy: float = 1
    dz: float = 1
    convergence_threshold: float = 0.05
```

the Grid object must be passed this object during initialization

#### grid.add_cell

The add_cell method call is fully defined as:

```python
add_cell(
 row1, 
 column1, 
 row2, 
 column2, 
 T_0, 
 material, 
 q_dot=0.0, 
 is_isothermal=False,
 )
```

It is important to note that the usable cells range from 1 to the number of cells that were initialized. So to fill the usable space with 100 degree aluminum you would use:

```python
    grid.add_cell(1, 1, ROWS, COLUMNS, 100.0, aluminum)  # Fill Grid
```

The cells are placed in the order they were initialized in so just place cells on top of each other as needed

#### Materials

A material is defined as follows:

```python
@dataclass
class Material:
    name: str
    thermal_conductivity: float | None = None
    is_convection: bool = False
    convection_coef: float | None = None
```

You can easily define more in materials.py and reference in a scenario file as needed.

#### Probes

A probe is defined as follows:

```python
@dataclass
class Probe:
    name: str
    row: int
    column: int
    visual: str = "@@"
```

Ensure that every probe visual string has two characters in order to maintain even spacing.

To use a probe in the scenario simply initialize one and place it in the probes list.
