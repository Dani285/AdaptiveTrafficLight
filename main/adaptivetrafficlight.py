import numpy as np
from collections import deque
import matplotlib
import matplotlib.pyplot as plt
import platform

if platform.system() == 'Darwin':
    matplotlib.use('MacOSX')
else:
    matplotlib.use('TkAgg')

# Define Parameters (Configuration Parameters)

# North: 0;
# South: 1;
# East: 2;
# West: 3;


Directions = ["North","South","East","West"]  # 4 traffic directions for the traffic light

# Phase 0: North-South,  Phase 1: West-East
Phases = [[0,1],[2,3]] # 2 phases

Scenarios = ["Symmetric","Asymmetric","Time-varying","Heavy","Fluctuating"] # 5 traffic scenarios (Symmetric, Asymmetric, Time-varying, Heavy, Fluctuating)

Duration = 3600 # Simulation time in seconds
Fixed_green = 30  # Fixed green light duration for each phase in seconds
Repetition = 10  # Number of times the simulation is repeated for each scenario
Min_green = 10 # Minimum green light duration for each phase in seconds
Max_green = 60 # Maximum green light duration for each phase in seconds
Base_green = 15 # Base green light duration for each phase in seconds
Queue_factor = 3 # Queue factor for the traffic light
Service_Interval = 2 # Service interval for each phase in seconds
Clearance = 3 # Clearance time for each phase in seconds


def generate_traffic(scenario, duration, seed):
    rng = np.random.default_rng(seed)
    traffic = np.zeros((duration,4)) # Initialize traffic array with zeros (duration x 4 directions)
    for t in range(duration):
        match scenario:
            case "Symmetric":
                rates = [0.25, 0.25, 0.25, 0.25] # Symmetric traffic rates for all directions
            case "Asymmetric":
                rates = [0.30, 0.08, 0.25, 0.06] # Asymmetric traffic rates for all directions
            case "Time-varying":
                if t < 900:
                    rates = [0.10, 0.08, 0.10, 0.08] # First phase when t < 900 s
                elif t < 1800:
                    rates = [0.30, 0.08, 0.25, 0.06]
                elif t < 2700:
                    rates = [0.08, 0.30, 0.06, 0.25] # Time-varying traffic rates
                else:
                    rates = [0.15, 0.15, 0.15, 0.15]
            case "Heavy":
                rates = [0.35, 0.30, 0.32, 0.28] # Heavy traffic rates for all directions
            case "Fluctuating":
                rates = rng.uniform(0.1,0.9,4) # Fluctuating traffic rates for all directions
            case _:
                rates = [0.25, 0.25, 0.25, 0.25] # Use symmetric traffic rates as the default option

        # Generate traffic for each direction based on the rates
        for direction in range(4):
            traffic[t,direction] = rng.poisson(rates[direction]) # Poisson distribution
    return traffic


# Adaptive Algorithm which calculates the green light duration using the number of vehicles waiting in the active phase
# Algorithm : G = G_min + (G_max-G_min) / (Q_active / Q_1+Q_2) (queue-ratio adaptive control)

def calc_adaptive_green(queues,active_phase):
    #Count vehicles in active phases
    active_queue = sum(len(queues[direction]) for direction in Phases[active_phase])  # Q_active

    #Count vehicles in the other phase
    other_phase = 1 - active_phase
    other_queue = sum(len(queues[direction]) for direction in Phases[other_phase])

    total_queue = active_queue + other_queue   # NS and EW

    # If there are no waiting , use default base green time
    if total_queue == 0:
        return Base_green

    # Calculate the green time according to the queue
    green_time = Min_green + ((Max_green - Min_green) * active_queue / total_queue)
    return green_time

# Simulates the Intersection second by second
# Each vehicle is stored in a queue.
def simulate_traffic(traffic,adaptive=False):

    traffic_duration = len(traffic)

    # Create four vehicle queues
    queues = [deque() for _ in range(4)]

    total_arrivals = 0
    total_departures = 0
    total_wait_time = 0
    maximum_queue = 0

    # Start with North and South
    current_phase = 0

    green_elapsed = 0
    clearance_rem = 0

    # Initial green duration
    if adaptive:
        green_duration = calc_adaptive_green(queues, current_phase)
    else:
        green_duration = Fixed_green

    # Traffic
    for t in range(traffic_duration):

        # Vehicle Arrivals
        for direction in range(4):

            arriving_vehicles = int(traffic[t, direction])

            for i in range(arriving_vehicles):
                queues[direction].append(t)

            total_arrivals += arriving_vehicles

        # Update Queue
        current_queue = sum(len(queue) for queue in queues)

        maximum_queue = max(maximum_queue, current_queue)

        # Clearance Interval
        if clearance_rem > 0:

            clearance_rem -= 1

            if clearance_rem == 0:

                # Switch to the other phase
                current_phase = 1 - current_phase

                green_elapsed = 0

                # Calculate new green duration
                if adaptive:
                    green_duration = calc_adaptive_green(queues, current_phase)
                else:
                    green_duration = Fixed_green
            continue

        # Vehicle departure
        if (green_elapsed + 1) % Service_Interval == 0:

            for direction in Phases[current_phase]:

                if queues[direction]:

                    arrival_time = queues[direction].popleft()

                    wait_time = t - arrival_time

                    total_wait_time += wait_time

                    total_departures += 1

        # Update green time accordingly
        green_elapsed += 1

        # Switching phase when green time expires
        if green_elapsed >= green_duration:
            clearance_rem = Clearance

    # Count waiting time vehicles who are still in the queue
    for queue in queues:

        for arrival_time in queue:

            total_wait_time += traffic_duration - arrival_time

    # Calculate metrics
    if total_arrivals > 0:
        average_wait_time = total_wait_time / total_arrivals
    else:
        average_wait_time = 0
    return {
        "average_wait": average_wait_time,
        "maximum_queue": maximum_queue,
        "throughput": total_departures
    }

def compare_results():
    results = {}
    for scenario in Scenarios:
        fixed_result = []
        adaptive_result = []

        for repetition in range(Repetition):
            n_seed = 42
            seed =  n_seed + repetition

            traffic = generate_traffic(scenario, Duration, seed)

            fixed = simulate_traffic(traffic, adaptive=False)
            adaptive = simulate_traffic(traffic, adaptive=True)

            fixed_result.append(fixed)
            adaptive_result.append(adaptive)

        results[scenario] = {
            "Fixed": {
                metric: np.mean([run[metric] for run in fixed_result])
                for metric in fixed_result[0]
            },
            "Adaptive": {
                metric: np.mean([run[metric] for run in adaptive_result])
                for metric in adaptive_result[0]
            }
        }

    return results

def print_results(results):

    print("Traffic Light Results")

    for scenario in Scenarios:

        print("\nScenario:\n", scenario)

        print(f"{"Metric:"}"
              f"{"Fixed:"}"
              f"{"Adaptive:"}")


        fixed = results[scenario]["Fixed"]
        adaptive = results[scenario]["Adaptive"]
        print(
            f"{'Average waiting time (s)':<25}"
            f"{fixed['average_wait']:>18.2f}"
            f"{adaptive['average_wait']:>18.2f}"
        )

        print(
            f"{'Maximum queue length':<25}"
            f"{fixed['maximum_queue']:>18.2f}"
            f"{adaptive['maximum_queue']:>18.2f}"
        )

        print(
            f"{'Throughput (vehicles)':<25}"
            f"{fixed['throughput']:>18.2f}"
            f"{adaptive['throughput']:>18.2f}"
        )

def plot_traffic(results):
    scenarios = Scenarios
    len_scenarios = len(scenarios)
    x = np.arange(len_scenarios)
    width = 0.35

    # Figure 1 Average waiting time for each scenario fixed vs adaptive
    fixed_wait = [results[s]["Fixed"]["average_wait"] for s in scenarios]
    adaptive_wait = [results[s]["Adaptive"]["average_wait"] for s in scenarios]
    plt.figure(figsize=(10,6))
    plt.bar(x - width / 2, fixed_wait, width, label="Fixed")
    plt.bar(x + width / 2, adaptive_wait, width, label="Adaptive")
    plt.xlabel("Scenario")
    plt.ylabel("Average Waiting Time (s)")
    plt.title("Average Waiting Time For Each Scenario (Fixed vs Adaptive)")
    plt.xticks(x, scenarios)
    plt.legend()
    plt.tight_layout()

    # Figure 2 Maximum Queue Length for each scenario fixed vs adaptive
    fixed_queue = [results[s]["Fixed"]["maximum_queue"] for s in scenarios]
    adaptive_queue = [results[s]["Adaptive"]["maximum_queue"] for s in scenarios]
    plt.figure(figsize=(10,6))
    plt.bar(x - width / 2, fixed_queue, width, label="Fixed")
    plt.bar(x + width / 2, adaptive_queue, width, label="Adaptive")
    plt.xlabel("Scenario")
    plt.ylabel("Maximum Queue Length (vehicles)")
    plt.title("Maximum Queue Length For Each Scenario (Fixed vs Adaptive)")
    plt.xticks(x, scenarios)
    plt.legend()
    plt.tight_layout()

    # Figure 3 Throughput for each scenario fixed vs adaptive
    fixed_throughput = [results[s]["Fixed"]["throughput"] for s in scenarios]
    adaptive_throughput = [results[s]["Adaptive"]["throughput"] for s in scenarios]
    plt.figure(figsize=(10,6))
    plt.bar(x - width / 2, fixed_throughput, width, label="Fixed")
    plt.bar(x + width / 2 , adaptive_throughput, width, label="Adaptive")
    plt.xlabel("Scenario")
    plt.ylabel("Throughput (vehicles)")
    plt.title("Throughput For Each Scenario (Fixed vs Adaptive)")
    plt.xticks(x,scenarios)
    plt.legend()
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main_results = compare_results()
    print_results(main_results)
    plot_traffic(main_results)