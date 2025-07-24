from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import QFT, QFTGate
import matplotlib.pyplot as plt
import numpy as np
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
from qiskit.quantum_info import Statevector
from gates import *
import random


def sampler(beta, ):
    return

#main loop (FIGURE 2)

lambda_list = [0.00, 0.25, 0.50, 0.75, 1.00, 1.25, 1.50, 1.75]
output_list =[]
exact_vals = []
simulator = AerSimulator()
lambda_val = 0.2

for t in time_list:
    qc = QuantumCircuit(4)
    

    U_dis(qc, lambda_val, 4, 1)
    
    qc.measure_all()
    qc = transpile(qc, simulator)
    test = simulator.run(qc, shots=1024)
    output = test.result()
    output_dict = output.get_counts()
    
    exact_sigma_z = analytic_solution(lambda_val, t)
    exact_vals.append(exact_sigma_z)
    
    numerator = 0
    denominator = sum(output_dict.values()) * 4
    for bitstring, count in output_dict.items():
        z_val = sum(1 if b == '0' else -1 for b in bitstring)
        print(f"{bitstring}: z = {z_val}, count = {count}")
        numerator += count * z_val

    sigma_z = numerator / denominator
    
    output_list.append(sigma_z)

#plot
plt.plot(time_list, exact_vals, 'b-', label="exact", color="green")
plt.plot(time_list, output_list, 'bo--', label="quantum sim", color="green")

plt.xlabel("time")
plt.ylabel("<σz>")
plt.title("λ = .2")
plt.legend()
plt.savefig("plots/figure6_.2.png")
plt.show()

