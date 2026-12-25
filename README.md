# EV Range Simulator

I started this project while learning Python and wanted to apply what I was
learning to something related to electrical engineering.

The first version was a simple calculator. Given a 75 kWh battery charged
to 80% and an energy consumption of 0.15 kWh/km, the estimated range
was 400 km.

But where does that 0.15 come from?

I decided to calculate energy consumption using the physical forces acting
on a moving vehicle and see how different driving conditions affect its range.

## How it works

The simulator takes into account aerodynamic drag, rolling resistance
and the component of gravity acting along the road.

The total force required to maintain a constant speed is given by

$$
F = \frac{1}{2}\rho C_d A v^2 + C_{rr}mg\cos(\theta) + mg\sin(\theta)
$$

The mechanical power required at the wheels is then calculated using

$$
P = Fv
$$

Drivetrain efficiency and auxiliary power consumption are taken into
account to estimate the power drawn from the battery.

When driving downhill, the model also accounts for energy recovered
through regenerative braking.

The estimated driving range is calculated by dividing the available
battery energy by the energy consumed per kilometre.

$$
R = \frac{E_{available}}{E_{consumption}}
$$

## Driving range and efficiency

The simulator calculates the estimated range at every integer speed
between 1 and 250 km/h and plots the results.

The red circle represents the selected driving speed, while the green
diamond indicates the speed that gives the highest estimated range
under the selected conditions.

One thing I found interesting was how air conditioning affects the
most efficient driving speed.

For a vehicle weighing 1800 kg with a 75 kWh battery charged to 80%,
on a flat road at 20°C, I obtained the following results.

| Parameter | AC off | AC medium |
|---|---:|---:|
| Driving speed | 100 km/h | 100 km/h |
| Consumption | 13.53 kWh/100 km | 15.03 kWh/100 km |
| Estimated range | 443.3 km | 399.1 km |
| Most efficient speed | 32 km/h | 51 km/h |
| Maximum estimated range | 770.3 km | 528.9 km |

At 50 km/h, travelling 100 km takes two hours. An air conditioner
drawing 1.5 kW would consume 3 kWh during that trip.

At 100 km/h, the same trip takes one hour, so the air conditioner
would only consume 1.5 kWh.

This explains why increasing auxiliary power consumption can shift
the most efficient driving speed upwards, even though the overall
range decreases.

## Running the simulator

Make sure Python is installed, then open a terminal in the project folder.

Install the required dependencies.

```bash
python -m pip install -r requirements.txt
```

Start the application.

```bash
python -m streamlit run app.py --server.address 127.0.0.1
```

The simulator will open in your browser.

## Project structure

| File | Purpose |
|---|---|
| `app.py` | User interface, interactive graphs and vehicle animation |
| `physics.py` | Physical equations and vehicle calculations |
| `requirements.txt` | Python dependencies |

## Limitations

The model assumes constant driving speed and road inclination.
It does not account for acceleration, traffic, wind or battery degradation.

Outside temperature currently affects air density. Its effect on
battery chemistry and usable capacity is not included.

The results are theoretical estimates and have not been validated
against real-world driving data.

## Author

Mario Khazen Merhej  
Incoming Electrical Engineering student  
Lebanese American University
