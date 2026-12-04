from sim_core import Material

aluminum = Material(name="Aluminum", thermal_conductivity=201)
steel = Material(name="Steel", thermal_conductivity=58)
insulator = Material(name="Insulator", thermal_conductivity=0.0001)
air = Material(name="air", is_convection=True, convection_coef=10)
