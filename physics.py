import math

GRAVITY = 9.81
AIR_PRESSURE = 101325
GAS_CONSTANT = 287.05


def calculate_energy(battery_capacity, battery_percentage):
    return battery_capacity * (battery_percentage / 100)


def calculate_air_density(temperature):
    kelvin = temperature + 273.15
    return AIR_PRESSURE / (GAS_CONSTANT * kelvin)


def calculate_drag(air_density, drag_coefficient, frontal_area, speed):
    velocity = speed/3.6
    drag_force = 0.5 * air_density * drag_coefficient * frontal_area * velocity**2
    return drag_force


def calculate_rolling_resistance(mass, rolling_coefficient, angle):
    angle_rad = math.radians(angle)
    rolling_force = rolling_coefficient * mass * GRAVITY * math.cos(angle_rad)
    return rolling_force


def calculate_slope_force(mass, angle):
    angle_rad = math.radians(angle)
    slope_force = mass * GRAVITY * math.sin(angle_rad)
    return slope_force


def calculate_total_force(drag_force, rolling_force, slope_force):
    total_force = drag_force + rolling_force + slope_force
    return total_force


def calculate_mechanical_power(total_force, speed):
    velocity = speed / 3.6
    mechanical_power = total_force * velocity
    return mechanical_power


def calculate_battery_power(mechanical_power, efficiency, regen_efficiency, auxiliary_power):

    if mechanical_power >= 0:
        battery_power = mechanical_power / efficiency

    else:
        battery_power = mechanical_power * regen_efficiency

    return battery_power + auxiliary_power


def calculate_consumption(battery_power, speed):
    power_kw = battery_power / 1000
    consumption = power_kw / speed
    return consumption


def calculate_range(available_energy, consumption):
    if consumption <= 0:
        return None

    driving_range = available_energy / consumption
    return driving_range
