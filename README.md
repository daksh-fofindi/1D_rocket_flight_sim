# 1D Rocket Flight Simulator

A simple Python-based 1D vertical rocket flight simulator built using Object-Oriented Programming (OOP) and CSV file I/O. It reads a motor thrust curve from a CSV file, steps through time (dt), calculates thrust, weight, drag, acceleration, velocity, and altitude, and logs the full flight data to a CSV file.

## Features
- **Motor Class:** Loads time vs. thrust data from `motor.csv` and returns thrust at any point during the burn.
- **Rocket Class:** Tracks rocket mass, simplified air drag, altitude, and velocity using Euler integration.
- **Terminal Output:** Prints a simple ASCII star bar graph during flight along with a summary (burn time, apogee, total flight time).
- **CSV Logging:** Saves time-stamped flight telemetry to `flight_log.csv` for plotting or inspection in Excel/Sheets.

## Project Structure
1D_rocket_fligh_sim/
├── motor.csv          # Input: motor thrust curve (time, thrust)
├── flight_log.csv     # Output: generated automatically after running
├── main_sim.py        # Main simulation script
└── README.md

Note: this simulation is dependent on mathematical equations. put the value correctly 
      and simulation will give you calculated simulation results