from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import QFT, QFTGate
import matplotlib.pyplot as plt
#from numpy import *
import numpy as np
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
from qiskit.quantum_info import Statevector
from gates import *


def phi_calculation(register: QuantumCircuit, lambda_val: float):
    return np.arccos(lambda_val / np.sqrt(1+ lambda_val**2))

def analytic_solution(lambda_val:float, t:float):
    ls = np.square(lambda_val)
    tempnumerator = 1+ 2*ls + np.cos(4*t*np.sqrt(1+ls))
    return tempnumerator/(2+2*ls)

def set_intial_time(register: QuantumCircuit, lambda_val: float, phi: float, time: float):
    set_initial(register, lambda_val)
    register.ry(phi, 0)
    phase_angle = 4 * time * np.sqrt(1+lambda_val ** 2)
    register.p(-np.pi/2 + phase_angle, 0)
    register.cx(0, 1)

#main loop (FIGURE 6)

time_list = [i/16 for i in range(0,32)]
output_list =[]
exact_vals = []
simulator = AerSimulator()
lambda_val = 0.2

for t in time_list:
    qc = QuantumCircuit(4)
    phi = phi_calculation(qc, lambda_val)
    set_intial_time(qc, lambda_val, phi, time=t)
    U_dis(qc, lambda_val, 4, 1)
    
    qc.measure_all()
    
    qc = transpile(qc, simulator)
    test = simulator.run(qc, shots=1024)
    output = test.result()
    output_dict = output.get_counts()
    
    exact_sigma_z = analytic_solution(lambda_val, t)
    exact_vals.append(exact_sigma_z)

    #sigma_z = sum(c*sum(1 if i=='0' else -1 for i in s) for s,c in output_dict.items()) / ( sum(output_dict.values())*4 )
    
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

