<h1 align="center">⚡ EV Range Simulator</h1>

<p align="center">
  A simulation of electric vehicle energy consumption and driving range.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white">
<img width="1768" height="936" alt="Screenshot 2026-12-25 224806" src="https://github.com/user-attachments/assets/190ff3e1-f309-4916-a0cc-23f4f8261856" />

---
## 📖 About the project

I started this project while learning Python and wanted to apply what I was learning to electrical engineering.

The first version was a simple calculator. Given a 75 kWh battery charged to 80% and an energy consumption of 0.15 kWh/km, the estimated driving range was 400 km.

But where does that 0.15 come from?

I decided to calculate energy consumption using the physical forces acting on a moving vehicle and investigate how different driving conditions affect its range.

---
## Development process

My focus was on understanding the mathematical model and translating it into Python, gradually moving from a basic range calculator to a more complete simulation.

Throughout the project, I worked with functions, loops, conditional statements, dictionaries and modular programming.

I used ChatGPT to develop the user interface, animations and interactive visual simulations. 

---
## ⚙️ How it works
The simulator takes vehicle specifications, driving conditions and climate control settings as inputs to estimate the vehicle's energy consumption and driving range.

| Step | Calculation | Description |
|:---:|---|---|
| 01 | 🔋 Available energy | Calculates the remaining battery energy. |
| 02 | 💨 Aerodynamic drag | Determines the air resistance acting on the vehicle. |
| 03 | 🛞 Rolling resistance | Estimates energy losses due to tyre deformation. |
| 04 | ⛰️ Slope force | Accounts for the effect of gravity on inclined roads. |
| 05 | 🚗 Total driving force | Combines the three forces acting on the vehicle. |
| 06 | ⚙️ Mechanical power | Calculates the power required at the wheels. |
| 07 | ⚡ Battery power | Accounts for drivetrain losses and auxiliary loads. |
| 08 | ♻️ Regenerative braking | Estimates energy recovered during downhill driving. |
| 09 | 📉 Energy consumption | Determines the energy consumed per kilometre. |
| 10 | 🛣️ Driving range | Estimates the distance the vehicle can travel. |

The simulator repeats these calculations for every integer speed between 1 and 250 km/h to determine the most energy-efficient driving speed under the selected conditions.

- 🔴 **Red circle** represents the selected driving speed.
- 🟢 **Green diamond** represents the most efficient driving speed.

---
## 📐 Mathematical model

Click on each equation to expand its formula and variable definitions.

<details>
<summary><b>🔋 01. Available battery energy</b></summary>

```math
E_a = C \times \frac{B}{100}
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| Eₐ | Available battery energy | kWh |
| C | Battery capacity | kWh |
| B | Battery charge percentage | % |

</details>

<details>
<summary><b>💨 02. Aerodynamic drag</b></summary>

```math
F_d = \frac{1}{2}\rho C_d A v^2
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| F<sub>d</sub> | Aerodynamic drag force | N |
| ρ | Air density | kg/m³ |
| C<sub>d</sub> | Drag coefficient | — |
| A | Frontal area | m² |
| v | Vehicle speed | m/s |

</details>

<details>
<summary><b>🛞 03. Rolling resistance</b></summary>

```math
F_r = C_{rr}mg\cos(\theta)
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| F<sub>r</sub> | Rolling resistance force | N |
| C<sub>rr</sub> | Rolling resistance coefficient | — |
| m | Vehicle mass | kg |
| g | Gravitational acceleration | m/s² |
| θ | Road inclination | ° |

</details>

<details>
<summary><b>⛰️ 04. Slope force</b></summary>

```math
F_s = mg\sin(\theta)
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| F<sub>s</sub> | Slope force | N |
| m | Vehicle mass | kg |
| g | Gravitational acceleration | m/s² |
| θ | Road inclination | ° |

</details>

<details>
<summary><b>🚗 05. Total driving force</b></summary>

```math
F_{total} = F_d + F_r + F_s
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| F<sub>total</sub> | Total driving force | N |
| F<sub>d</sub> | Aerodynamic drag | N |
| F<sub>r</sub> | Rolling resistance | N |
| F<sub>s</sub> | Slope force | N |

</details>

<details>
<summary><b>⚙️ 06. Mechanical power</b></summary>

```math
P_{mech} = F_{total}v
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| P<sub>mech</sub> | Mechanical power | W |
| F<sub>total</sub> | Total driving force | N |
| v | Vehicle speed | m/s |

</details>

<details>
<summary><b>⚡ 07. Battery power</b></summary>

```math
P_{battery} = \frac{P_{mech}}{\eta} + P_{aux}
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| P<sub>battery</sub> | Battery power | W |
| P<sub>mech</sub> | Mechanical power | W |
| η | Drivetrain efficiency | — |
| P<sub>aux</sub> | Auxiliary power | W |

</details>

<details>
<summary><b>♻️ 08. Regenerative braking</b></summary>

When mechanical power is negative, part of the energy is recovered.

```math
P_{battery} = P_{mech}\eta_{regen} + P_{aux}
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| P<sub>battery</sub> | Net battery power | W |
| P<sub>mech</sub> | Mechanical power | W |
| η<sub>regen</sub> | Regenerative braking efficiency | — |
| P<sub>aux</sub> | Auxiliary power | W |

</details>

<details>
<summary><b>📉 09. Energy consumption</b></summary>

```math
E_{consumption} = \frac{P_{battery}}{1000u}
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| E<sub>consumption</sub> | Energy consumption | kWh/km |
| P<sub>battery</sub> | Battery power | W |
| u | Vehicle speed | km/h |

</details>

<details>
<summary><b>🛣️ 10. Estimated driving range</b></summary>

```math
R = \frac{E_a}{E_{consumption}}
```

| Symbol | Description | Unit |
|:---:|---|:---:|
| R | Estimated driving range | km |
| Eₐ | Available battery energy | kWh |
| E<sub>consumption</sub> | Energy consumption | kWh/km |

</details>

---
## 📊 Simulation results

### Effect of air conditioning on driving range

I wanted to see how much air conditioning affects driving range and whether it changes the most efficient driving speed.

I ran two simulations using the following conditions.

| Parameter | Value |
|---|---:|
| Battery capacity | 75 kWh |
| Battery charge | 80% |
| Vehicle mass | 1800 kg |
| Driving speed | 100 km/h |
| Outside temperature | 20°C |
| Road inclination | 0° |
| Drivetrain efficiency | 90% |
| Drag coefficient | 0.23 |
| Frontal area | 2.3 m² |
| Rolling resistance coefficient | 0.010 |
| Base auxiliary power | 500 W |
### Results

| Parameter | AC off | AC medium |
|---|---:|---:|
| Available energy | 60 kWh | 60 kWh |
| AC power | 0 W | 1500 W |
| Energy consumption (kWh/100 km) | 13.53 | 15.03 |
| Estimated range | 443.3 km | 399.1 km |
| Most efficient speed | 32 km/h | 51 km/h |
| Maximum estimated range | 770.3 km | 528.9 km |

### 🔍 What I noticed

Turning on the air conditioning reduced the estimated range by approximately 10% at 100 km/h.

What I found more interesting was that the most efficient driving speed increased from 32 km/h to 51 km/h.

At 50 km/h, travelling 100 km takes two hours. An air conditioner drawing 1.5 kW consumes 3 kWh during that trip.

At 100 km/h, the same distance takes one hour, reducing the air conditioning energy consumption to 1.5 kWh.

Driving faster reduces the time during which auxiliary systems consume energy. However, aerodynamic drag increases with the square of speed. The balance between these two effects determines the most efficient driving speed in the simulation.

> [!NOTE]
> These results are based on a theoretical model under constant driving conditions.

## 💻 Running the simulator

### 1. Download the project

Click **Code → Download ZIP** and extract the folder.

### 2. Install the dependencies

Make sure Python is installed, then open a terminal inside the project folder and run:

```bash
python -m pip install -r requirements.txt
```

### 3. Launch the simulator

```bash
python -m streamlit run app.py --server.address 127.0.0.1
```

The simulator should open automatically in your browser.

If it doesn't, open [http://localhost:8501](http://localhost:8501).

---
## 📂 Project structure

| File | Purpose |
|---|---|
| `app.py` | Main application, user interface, interactive graphs and animations. |
| `physics.py` | Mathematical equations and physical calculations used by the simulator. |
| `requirements.txt` | Python dependencies required to run the application. |
| `README.md` | Project documentation, mathematical model and simulation results. |

I separated the physics calculations from the main application to make the code easier to understand, test and modify.

---

## ⚠️ Limitations

The simulator uses a simplified mathematical model and makes several assumptions.

| Parameter | Limitation |
|---|---|
| Driving speed | Assumes constant speed without acceleration or deceleration. |
| Road inclination | Remains constant throughout the simulated journey. |
| Temperature | Affects air density but does not account for changes in battery performance. |
| Wind | Assumes no headwind or tailwind. |
| Battery degradation | Does not account for capacity loss over time. |
| Drivetrain efficiency | Remains constant regardless of motor speed and torque. |
| Regenerative braking | Uses a fixed recovery efficiency without accounting for battery charging limits. |
| Air conditioning | Uses a constant power draw for each intensity level. |
| Traffic | Does not account for stops or urban driving cycles. |

> [!IMPORTANT]
> The estimated driving range is based on theoretical calculations and has not been validated against real-world vehicle data.

---
