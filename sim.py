"""
1D flight and trajectory simulator:
Builds a Rocket and Motor class structure that steps through time (dt),
calculates thrust, drag, altitude, and velocity, and saves run data to a CSV file.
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

        self.burn_time = self.thrust_data[-1][0] if self.thrust_data else 0.0

    def get_thrust(self, current_time):
        if current_time < 0 or current_time >= self.burn_time:
            return 0.0

        for i in range(len(self.thrust_data) - 1):
            t1, f1 = self.thrust_data[i]
            t2, f2 = self.thrust_data[i + 1]
            if t1 <= current_time <= t2:
                return f1
        return 0.0


class Rocket:
    def __init__(self, mass, drag_fac, motor, altitude=0.0, velocity=0.0):
        self.mass = mass          # kg
        self.drag_fac = drag_fac  # simplified drag factor
        self.motor = motor        # Motor object
        self.altitude = altitude  # meters
        self.velocity = velocity  # m/s

    def update(self, current_time, dt, g=9.81):
        thrust = self.motor.get_thrust(current_time)
        weight = self.mass * g
        drag = self.drag_fac * self.velocity * abs(self.velocity)

        net_force = thrust - weight - drag
        acceleration = net_force / self.mass

        self.velocity += acceleration * dt
        self.altitude += self.velocity * dt

        # Prevent rocket from going underground
        if self.altitude < 0.0:
            self.altitude = 0.0
            self.velocity = 0.0

        return thrust, acceleration


def run_simulation():
    # Setup motor, rocket, and simulation settings
    m1 = Motor("motor.csv")
    r1 = Rocket(mass=0.5, drag_fac=0.01, motor=m1)

    time = 0.0
    dt = 0.05  # seconds per step
    max_altitude = 0.0
    apogee_time = 0.0

    with open("flight_log.csv", mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["time_s", "altitude_m", "velocity_ms", "acceleration_ms2", "thrust_N"])

        while True:
            thrust, accel = r1.update(time, dt)

            # Track highest point (apogee)
            if r1.altitude > max_altitude:
                max_altitude = r1.altitude
                apogee_time = time

            # Save step to flight_log.csv
            writer.writerow([
                round(time, 2),
                round(r1.altitude, 2),
                round(r1.velocity, 2),
                round(accel, 2),
                round(thrust, 2)
            ])

            # Print a simple terminal bar graph every 0.2 seconds
            if round(time * 100) % 20 == 0:
                stars = int(r1.altitude / 2)
                print(f"T={round(time, 1):4.1f}s | Alt={round(r1.altitude, 1):5.1f}m | {'*' * stars}")

            time += dt

            # Stop once the rocket returns to the ground after liftoff
            if time > 0.2 and r1.altitude <= 0.0:
                break

    print("\n--- Flight Summary ---")
    print(f"Burn Time:   {round(m1.burn_time, 2)} s")
    print(f"Apogee:      {round(max_altitude, 2)} m at T={round(apogee_time, 2)} s")
    print(f"Total Time:  {round(time, 2)} s")
    print("Saved data to flight_log.csv")


if __name__ == "__main__":
    run_simulation()