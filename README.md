# District Heating Digital Twin

A Python-based digital twin for hydraulic simulation and analysis of district heating networks using `pandapipes`.

## Project Overview

This project demonstrates how a district heating network can be modeled, simulated, and analyzed using Python.

The current version represents a simplified district heating supply network consisting of:

- one heating plant
- one distribution node
- three consumers
- four pipes with different mass flow rates
- hydraulic pressure calculations
- pipe velocity calculations
- pressure loss analysis

The current model successfully calculates the hydraulic behavior of the network and verifies that the total mass flow in the main supply pipe equals the combined demand of all three consumers.

## Motivation

District heating networks play an important role in the transition toward more efficient and sustainable energy systems. Digital twins can support network planning, operational analysis, optimization, and data-driven decision-making.

The purpose of this project is to combine my professional background in energy systems and industrial engineering with Python, data engineering, and digital twin technologies.

## Current Network Architecture

The first version of the model uses the following simplified architecture:

```text
                    ┌── Consumer 1 (0.8 kg/s)
                    │
Heating Plant ── Distribution Node ── Consumer 2 (0.6 kg/s)
                    │
                    └── Consumer 3 (0.4 kg/s)
```

The heating plant provides a pressure boundary condition of 5 bar.

The main supply pipe transports a total mass flow of:

```text
0.8 + 0.6 + 0.4 = 1.8 kg/s
```

## Current Simulation Results

The hydraulic simulation successfully converges and produces the following example results:

### Junction pressures

| Junction | Pressure [bar] |
|---|---:|
| Heating Plant / Supply | 5.000 |
| Distribution Node | 4.997 |
| Consumer 1 | 4.987 |
| Consumer 2 | 4.991 |
| Consumer 3 | 4.994 |

### Pipe results

| Pipe | Mass Flow [kg/s] | Mean Velocity [m/s] | Inlet Pressure [bar] | Outlet Pressure [bar] |
|---|---:|---:|---:|---:|
| Main Supply Pipe | 1.8 | 0.105 | 5.000 | 4.997 |
| Pipe to Consumer 1 | 0.8 | 0.163 | 4.997 | 4.987 |
| Pipe to Consumer 2 | 0.6 | 0.122 | 4.997 | 4.991 |
| Pipe to Consumer 3 | 0.4 | 0.082 | 4.997 | 4.994 |

These results demonstrate the expected hydraulic behavior: higher mass flow leads to increased flow velocity and, under otherwise comparable conditions, greater pressure losses.

## Technology Stack

- Python
- pandapipes
- pandas
- NumPy
- Matplotlib
- pytest
- Git
- GitHub

## Project Structure

```text
district-heating-digital-twin/
│
├── data/
│
├── notebooks/
│
├── results/
│   └── figures/
│
├── src/
│   ├── __init__.py
│   ├── network_builder.py
│   └── simulation.py
│
├── tests/
│   └── test_network_builder.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation

To run this project locally, first clone the repository:

```bash
git clone https://github.com/makromikro/district-heating-digital-twin.git
cd district-heating-digital-twin
```

Create a Python virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Running the Simulation

From the project root directory, run:

```bash
python -m src.simulation
```

The simulation outputs:

- convergence status
- junction pressures
- mass flow through each pipe
- average flow velocities
- inlet and outlet pressures

## Running the Tests

Run the automated tests with:

```bash
pytest -v
```

## Roadmap

- [x] Create a basic hydraulic district heating network
- [x] Model one heating plant and three consumers
- [x] Calculate junction pressures
- [x] Calculate pipe mass flows and velocities
- [x] Analyze pressure losses
- [x] Add automated tests
- [ ] Add thermal simulation and heat losses
- [ ] Model a closed supply and return network
- [ ] Add realistic heat consumers
- [ ] Add 24-hour demand profiles
- [ ] Import network data from CSV files
- [ ] Implement automated data quality checks
- [ ] Add network visualizations
- [ ] Build an interactive Streamlit dashboard
- [ ] Add anomaly detection
- [ ] Add PostgreSQL data storage
- [ ] Add GitHub Actions for automated testing

## Future Vision

The long-term goal is to develop this project from a basic hydraulic simulation into a more complete digital twin platform for district heating networks.

Future versions will combine:

```text
Network Data
      ↓
Data Validation
      ↓
Hydraulic & Thermal Simulation
      ↓
Time-Series Analysis
      ↓
Anomaly Detection
      ↓
Interactive Dashboard
```

## Author

**Burak Bayindirli**

Engineer with a background in Energy Systems, Mechanical Engineering, industrial plant engineering, technical project management, data analysis, Python, and Generative AI.

My goal is to combine engineering expertise with data and AI technologies to develop practical solutions for energy and industrial applications.