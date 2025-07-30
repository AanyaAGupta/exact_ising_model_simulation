from qiskit import QuantumCircuit, transpile
import matplotlib.pyplot as plt
import numpy as np
from qiskit_aer import AerSimulator

from gates import *


def sampler(beta, l, shots):
    states = [''.join(map(str, i)) for i in np.ndindex((2, 2, 2, 2))] # eigenstates in the fermion basis 
    p = np.exp(-1*beta*np.array([energy(state, l) for state in states])) # probability distribution
    return np.random.choice(states, shots, True, p/np.sum(p))

def energy(state, l):
    """cos_term = [1, 0, -1, 0]    # evaluation of cos(2pik/n) = cos([0, pi/2, pi, 3pi/2])
    single_excitation = np.sqrt(1+l*l-2*l*cos_term)    # epsilon or omega or energies or eigenvalues"""
    # these two evalute to:
    single_excitation = np.array([l-1, np.sqrt(1+l*l), l+1, np.sqrt(1+l*l)])
    ener = 0
    for i in range(4):
        if state[i] == '1':
            ener += single_excitation[i]
    return ener
            

def apply_state(qc, state):
    for i in range(4):
        if state[i] == '1':
            qc.x(i)
            
def analytical_thermal(beta, l):
    single_excitation = np.array([l-1, np.sqrt(1+l*l), l+1, np.sqrt(1+l*l)])
    num = [l-1, l, l+1, l]
    mag = 0
    return np.sum((num/single_excitation)*np.tanh(beta*single_excitation))/4

# analytical graph

a_size = [340, 330]

a_lambda_list = np.linspace(0, 2, a_size[0])
a_beta_list = np.linspace(0, 20, a_size[1])

X,Y = np.meshgrid(a_lambda_list, a_beta_list)
analytical_vec = np.vectorize(analytical_thermal)
plt.contourf(X, Y, analytical_vec(Y, X), levels=10, cmap='viridis')
plt.xlabel("λ")
plt.ylabel("β")
plt.colorbar(label='<σz>')
plt.title("")
plt.savefig("plots/figure2anal.png")
plt.show()

#main loop (FIGURE 2)

size = [34, 33, 3, 3]

lambda_list = np.linspace(0, 2, size[0])
beta_list = np.linspace(0, 20, size[1])

output_list = []

simulator = AerSimulator()
lambda_val = 0.2

for beta in beta_list:

    output_list.append([])
    
    for lambda_val in lambda_list:
        results = {}
        print(f"beta:{beta}, lambda:{lambda_val}")
        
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

plt.pcolormesh(lambda_list, beta_list, output_list, cmap='viridis') #gourad shading looks bad here 
plt.xlabel("λ")
plt.ylabel("β")
plt.colorbar(label='<σz>')
plt.title("")
plt.savefig("plots/figure2.png")
plt.show()

