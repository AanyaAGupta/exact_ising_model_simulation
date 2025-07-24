from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import QFT, QFTGate
import matplotlib.pyplot as plt
import numpy as np
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
from qiskit.quantum_info import Statevector
from gates import *


def sampler(beta, l, shots):
    """cos_term = [1, 0, -1, 0]    # evaluation of cos(2pik/n) = cos([0, pi/2, pi, 3pi/2])
    spectrum = np.sqrt(1+l*l-2*l*cos_term)    # epsilon or omega or energies or eigenvalues"""
    # these two evalute to:
    spectrum = np.array([l-1, np.sqrt(1+l*l), l+1, np.sqrt(1+l*l)])
    # then
    p = np.exp(-1*beta*spectrum) # probability distribution
    states = ['1000', '0100', '0010', '0001'] # eigenstates in the fermion basis 
    return np.random.choice(states, shots, True, p/np.sum(p))

def apply_state(qc, state):
    for i in range(4):
        if state[i] == 1:
            qc.x(i)

#main loop (FIGURE 2)

size = [30, 30, 3, 3]

lambda_list = np.linspace(0, 2, size[0])
beta_list = np.linspace(0, 20, size[1])

output_list = []

simulator = AerSimulator()
lambda_val = 0.2

for beta in beta_list:
    output_list.append([])
    
    for lambda_val in lambda_list:
        results = {}
        print("beta:{beta}, lambda:{lambda_val}")
        
        for state in sampler(beta, lambda_val, size[2]):
            
            qc = QuantumCircuit(4)
            
            apply_state(qc, state)
            U_dis(qc, lambda_val, 4, 1)                 
            qc.measure_all()
            
            qc = transpile(qc, simulator)
            test = simulator.run(qc, shots=size[3])
            
            output = test.result().get_counts()
            results = {i:results.get(i,0) + output.get(i,0) for i in results.keys() | output.keys()} # collate between all samples of a sampler call
        
        numerator = 0           
        denominator = sum(results.values()) * 4
        for bitstring, count in results.items():
            z_val = sum(1 if b == '0' else -1 for b in bitstring)
            numerator += count * z_val
        sigma_z = numerator / denominator
        
        output_list[-1].append(sigma_z)


#plot

plt.pcolormesh(beta_list, lambda_list, output_list, cmap='viridis')
plt.xlabel("λ")
plt.ylabel("β")
plt.colorbar(label='<σz>')
plt.title("")
plt.legend()
plt.savefig("plots/figure2.png")
plt.show()

