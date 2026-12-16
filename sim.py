"""
1D flight and tracjectory simulator:
Problem statement:
Build a Rocket and Motor class structure that steps through time(dt). Clculates thrust,
drag, mass burn, altitude and velocity and saves run data to a CSV file so you can
inspect flight curves later.
"""

import csv

class Motor:
    def __init__(self, filename="motor.csv"):
        self.thrust_data = []
        
        with open(filename, mode="r", newline="") as file:
            reader = csv.DictReader(file)
            
            for row in reader:
                t = float(row["time"])
                f = float(row["thrust"])
                self.thrust_data.append((t, f))

#defining
class Rocket:
    def __init__(self, mass, drag_fac, altitude, velocity):
        self.mass = mass
        self.drag_fac = drag_fac
        self.altitude = altitude
        self.velocity = velocity
        pass