Adaptive Traffic Light System

1. Project Overview

The Adaptive Traffic Light System is a Python-based traffic simulation that models a four-way road intersection controlled by traffic lights.

The main objective of this project is to compare a traditional fixed-time traffic light system** with an adaptive traffic light system that adjusts green-light durations according to the number of waiting vehicles.

Unlike traditional traffic lights, which use predefined green-light durations, the adaptive controller dynamically calculates how much green time each traffic phase should receive based on the current traffic queues.

The system is evaluated under different traffic conditions to investigate whether adaptive control can improve traffic flow and reduce vehicle waiting times.

2. Main Objectives

- Simulate a four-direction road intersection.
- Generate random vehicle arrivals using a Poisson distribution.
- Implement FIFO queues for vehicle management.
- Develop a queue-based adaptive traffic-light algorithm.
- Compare fixed-time and adaptive traffic-light control.
- Evaluate both systems under different traffic scenarios.
- Visualize and analyze the simulation results.

3. Technologies Used

- Python – Main programming language.
- NumPy – Numerical calculations and random traffic generation.
- **Matplotlib** – Data visualization and comparison charts.
- **Collections (deque)** – FIFO queue implementation.
- **CSV** – Optional data storage and export.

4. Intersection

The simulation represents a four-way intersection with four traffic directions:

- North
- South
- East
- West

The traffic lights operate in two phases:

Phase Active directions
North–South  North and South 
East–West  East and West 

Only one phase can have a green light at a time. A clearance period is included between phases to prevent both directions from receiving green signals simultaneously.

5. Traffic Generation

Vehicle arrivals are generated using a Poisson distribution, which is commonly used to model random arrival events.

The mathematical representation is:

\[
A_{d,t} \sim \operatorname{Poisson}(\lambda_d(t))
\]

Where:

- \(A_{d,t}\) represents the number of vehicles arriving from direction \(d\) at time \(t\).
- \(\lambda_d(t)\) represents the average vehicle arrival rate for that direction.

The simulation includes five different traffic scenarios:

Scenario      Description 
Symmetric     Similar traffic intensity in all four directions. 
Asymmetric    Different traffic intensities between directions. 
Time-varying  Traffic intensity changes during the simulation. 
Heavy         High traffic intensity in all directions. 
Fluctuating.  Randomly changing traffic intensity over time. |

These scenarios allow the two traffic-light controllers to be evaluated under different traffic conditions.

6. Queue Management

Each traffic direction has its own FIFO (First In, First Out) queue.

Every vehicle's arrival timestamp is stored in its corresponding queue.

When a vehicle is allowed to pass through the intersection, it is removed from the beginning of the queue.

This approach makes it possible to calculate individual vehicle waiting times and monitor the number of vehicles waiting in each direction.

7. Traffic Light Control Algorithm

Two different traffic-light control methods are implemented.

Fixed-Time Traffic Light Control

The fixed-time controller uses a predefined green-light duration for every traffic phase.

In this project:

- Green-light duration: 30 seconds**
- North–South and East–West phases alternate.
- The duration does not depend on the number of waiting vehicles.

This controller represents a traditional fixed-cycle traffic-light system and serves as the baseline for comparison.

Adaptive Traffic Light Control

The adaptive controller calculates the green-light duration according to the number of vehicles waiting in the upcoming traffic phase.

The algorithm uses the following formula:

\[
G = G_{\min} + (G_{\max}-G_{\min})
\frac{Q_{\text{active}}}{Q_{\text{total}}}
\]

Where:

- \(G\) – Calculated green-light duration.
- \(G_{\min}\) – Minimum green-light duration (10 seconds).
- \(G_{\max}\) – Maximum green-light duration (60 seconds).
- \(Q_{\text{active}}\) – Number of vehicles waiting in the upcoming active phase.
- \(Q_{\text{total}}\) – Total number of waiting vehicles in all four directions.

Example:

Assume the following queue lengths:

Direction      Waiting vehicles 

 North          20 
 South          10 
 East            5 
 West            5 
 Total.         40

The North–South phase has 30 waiting vehicles, while the East–West phase has 10.

For the North–South phase:

\[
G = 10 + (60-10)\frac{30}{40}
\]

\[
G = 47.5 \text{ seconds}
\]

For the East–West phase:

\[
G = 10 + (60-10)\frac{10}{40}
\]

\[
G = 22.5 \text{ seconds}
\]

Therefore, the phase with more waiting vehicles receives a longer green-light duration.

The green duration is recalculated when a new phase is selected. It is not continuously adjusted while the current phase is active.

If no vehicles are waiting, the algorithm uses the default green duration of 15 seconds.

8. Simulation

The simulation operates in one-second time steps and follows these steps:

1. Generate vehicle arrivals using the predefined traffic data.
2. Add arriving vehicles to their corresponding FIFO queues.
3. Check whether the traffic light is in its clearance period.
4. If the clearance period has ended, allow vehicles to leave during the active green phase.
5. Remove vehicles from the active queues according to the service interval.
6. Calculate the waiting time of each departing vehicle.
7. Check whether the current green-light duration has expired.
8. Switch to the other traffic phase after the clearance period.
9. Continue until the simulation duration is reached.
10. Calculate the final performance indicators.

The simulation duration is 3600 seconds (1 hour).

9. Performance Evaluation

The fixed-time and adaptive controllers are evaluated using three main performance indicators.

Average Waiting Time

Measures the average time vehicles spend waiting before passing through the intersection.

\[
W_{\text{avg}} =
\frac{\text{Total waiting time}}{\text{Total arriving vehicles}}
\]

A lower value indicates better performance.

Maximum Queue Length

Represents the maximum total number of vehicles waiting across all four directions at any point during the simulation.

A lower value generally indicates less congestion.

Throughput

Represents the total number of vehicles that successfully pass through the intersection during the simulation.

A higher value indicates greater traffic-processing capacity.

Experiment

To ensure a fair comparison, both traffic-light controllers receive exactly the same generated traffic data.

Each traffic scenario is simulated 10 times, using different random seeds.

The results are averaged across the repetitions to reduce the influence of random variations in vehicle arrivals.

The simulation compares:

- Fixed-time control
- Adaptive control

For each of the five traffic scenarios.

11. Results and Visualization

The program displays the simulation results in a comparison table and generates three bar charts.

The charts compare:

1. Average waiting time.
2. Maximum queue length.
3. Total throughput.

The results help identify the conditions under which adaptive traffic-light control performs better or worse than traditional fixed-time control.

The adaptive algorithm is not guaranteed to outperform the fixed controller in every scenario. Its performance depends on the traffic distribution and the selected parameters.

12. Project Structure

A simple project structure is:

AdaptiveTrafficLightSystem/
│
├── adaptivetrafficlight.py
├── README.md
├── requirements.txt

13. Installation 

Requirements

- Python 3.9 or newer
- NumPy
- Matplotlib

Install Dependencies

Clone the repository:
bash
git clone https://github.com/YOUR_USERNAME/AdaptiveTrafficLightSystem.git

Navigate to the project directory:
bash
cd AdaptiveTrafficLightSystem


Install the required libraries:

pip install numpy matplotlib

Run the Simulation
bash

python adaptivetrafficlight.py

The program executes the traffic simulations, compares the fixed and adaptive controllers, prints the results, and displays the comparison charts.

14. Limitations and Future Improvements

This project is an educational traffic simulation designed to investigate queue-based adaptive traffic-light control.

The current model focuses on vehicle arrivals, waiting queues, traffic phases, and vehicle departures.

Possible future improvements include:

- Introducing more advanced adaptive control algorithms.
- Considering individual vehicle waiting times when selecting green durations.
- Predicting future traffic arrivals.
- Adding pedestrian crossing phases.
- Supporting turning movements.
- Testing the model with real-world traffic data.
- Developing a graphical user interface.
- Comparing additional traffic-control strategies.

15. Conclusion

The project demonstrates how adaptive traffic-light control can be implemented using a queue-based decision-making algorithm.

