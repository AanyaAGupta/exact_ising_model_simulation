from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import QFT, QFTGate
import matplotlib.pyplot as plt
#from numpy import *
import numpy as np
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
from qiskit.quantum_info import Statevector
from gates import *
import math

def set_initial(register: QuantumCircuit, lambda_val: float):
    if(lambda_val < 1):
        register.x(3)
    return register

#fSWAP(qc, 0, 1)

# print(qc)
# qc.draw(output="mpl")
# plt.show()

# qft_gate = QFT(num_qubits=2).to_gate()
#inverse_qft_gate = QFT(num_qubits=2, inverse=True).to_gate()
# qc.compose(inverse_qft_gate)

def analytic_ground_state(l): #figure 5 analytical
    b = (math.sqrt(1+l*l)+l)**2
    m = (b-1)/2 if l<1 else b
    m /= b+1
    return m

#main loop (FIGURE 5)
lambda_list = [0.00, 0.25, 0.50, 0.75, 1.00, 1.25, 1.50, 1.75]
output_list =[]
simulator = AerSimulator()

for lam in lambda_list:
    qc = QuantumCircuit(4)
    set_initial(qc, lam)
    print(f"λ = {lam} → initial state: {'|0001⟩' if lam < 1 else '|0000⟩'}")
    U_dis(qc, lam, 4, 1)
    
    qc.measure_all()
    
    qc = transpile(qc, simulator)
    test = simulator.run(qc, shots=1024)
    output = test.result()
    output_dict = output.get_counts()
    
    numerator = 0
    denominator = sum(output_dict.values()) * 4
    for bitstring, count in output_dict.items():
        z_val = sum(1 if b == '0' else -1 for b in bitstring)
        print(f"{bitstring}: z = {z_val}, count = {count}")
        numerator += count * z_val

    sigma_z = numerator / denominator
    #sigma_z = sum(c*sum(1 if i=='0' else -1 for i in s) for s,c in output_dict.items()) / ( sum(output_dict.values())*4 ) #UPDATE
    print(qc.depth())
    output_list.append(sigma_z)
    print(list(zip(lambda_list, output_list)))


#plot
plt.plot(lambda_list, output_list, 'o-')
x = np.linspace(lambda_list[0], lambda_list[-1], 100)
plt.plot(x, [analytic_ground_state(i) for i in x])
plt.xlabel("λ")
plt.ylabel("<σz>")
plt.savefig("plots/figure5.png")
plt.show()

