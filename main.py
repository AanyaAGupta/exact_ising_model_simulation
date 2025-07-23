from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import QFT, QFTGate
import matplotlib.pyplot as plt
#from numpy import *
import numpy as np
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
from qiskit.quantum_info import Statevector



def set_initial(register: QuantumCircuit, lambda_val: float):
    if(lambda_val < 1):
        register.x(3)
    return register

def phi_calculation(register: QuantumCircuit, lambda_val: float):
    return np.arccos(lambda_val / np.sqrt(1+ lambda_val**2)) / 2

def analytic_solution(lambda_val:float, t:float):
    ls = np.square(lambda_val)
    tempnumerator = 1+ 2*ls + np.cos(4*t*np.sqrt(1+ls))
    return tempnumerator/(2+2*ls)

def set_intial_time(register: QuantumCircuit, lambda_val: float, phi: float, time: float):
    #set_initial(register, lambda_val)
    register.ry(phi, 0)
    phase_angle = 4 * time * np.sqrt(1+lambda_val ** 2)
    register.p(phase_angle, 0)
    register.cx(0, 1)


def fSWAP(register: QuantumCircuit, q1: int, q2: int):
    register.swap(q1, q2)
    register.cz(q1, q2)

#fSWAP(qc, 0, 1)

# print(qc)
# qc.draw(output="mpl")
# plt.show()

# qft_gate = QFT(num_qubits=2).to_gate()
#inverse_qft_gate = QFT(num_qubits=2, inverse=True).to_gate()
# qc.compose(inverse_qft_gate)

def inverse_fourier_transform(circuit: QuantumCircuit, q1: int, q2: int, k:int, n:int=4):
    circuit.cz(q1, q2)
    circuit.cx(q1, q2)
    circuit.ch(q2, q1)
    circuit.cx(q1, q2)
    circuit.p(-2*np.pi*k / n, q1)


def fourier_transform(circuit: QuantumCircuit, q1: int, q2: int, k:int, n:int = 4):
    circuit.p(2*np.pi*k / n, q1)
    circuit.cx(q1, q2)
    circuit.ch(q2, q1)
    circuit.cx(q1, q2)
    circuit.cz(q1, q2)

    

def theta_calc(n: int, k: int, lambda_val: float):
    numerator = lambda_val - np.cos((2 * np.pi * k) / float(n))
    denominator = np.sqrt(np.square(numerator) + (np.sin((2*np.pi*k) / n)**2))
    
    return np.arccos(numerator/denominator)


def bogoliubov(circuit: QuantumCircuit, q1:int, q2: int, theta: float):
    circuit.x(q2)
    circuit.cx(q2, q1)
    circuit.crx(theta, q1, q2)
    circuit.cx(q2, q1)
    circuit.x(q2)

def inverse_bogoliubov(circuit: QuantumCircuit, q1:int, q2: int, theta: float):
    circuit.x(q2)
    circuit.cx(q2, q1)
    circuit.crx(-1*theta, q1, q2)
    circuit.cx(q2, q1)
    circuit.x(q2)
    
def U_dis(circuit: QuantumCircuit, lambda_val: float, n: int, k: int):
    #phi = phi_calculation(qc, lam)
    #set_intial_time(qc, lam, phi, time=0)
    theta = theta_calc(n, k, lambda_val)
    inverse_bogoliubov(circuit, 0, 1, theta)

    circuit.x(2)
    circuit.x(3)

    inverse_fourier_transform(circuit, 0, 1, 1)
    inverse_fourier_transform(circuit, 2, 3, 0)
    fSWAP(circuit, 1, 2)
    inverse_fourier_transform(circuit, 0, 1, 0)
    inverse_fourier_transform(circuit, 2, 3, 0)
    fSWAP(circuit, 1, 2)
    #print(circuit)

#def calculate_exact_sigma_z():
    
#def analytic_ground_state(l): #figure 5 analytical
    #b = (Math.sqrt(1+l*l)+l)**2
    #m = (b-1)/2 if l<1 else b
    #m /= b+1
    #return m

#main loop (FIGURE 5)
# lambda_list = [0.00, 0.25, 0.50, 0.75, 1.00, 1.25, 1.50, 1.75]
# output_list =[]
# simulator = AerSimulator()

# for lam in lambda_list:
#     qc = QuantumCircuit(4)
#     set_initial(qc, lam)
#     U_dis(qc, lam, 4, 1)
    
#     qc.measure_all()
    
#     qc = transpile(qc, simulator)
#     test = simulator.run(qc, shots=1024)
#     output = test.result()
#     output_dict = output.get_counts()
    
#     sigma_z = sum(c*sum(1 if i=='0' else -1 for i in s) for s,c in output_dict.items()) / ( sum(output_dict.values())*4 ) #UPDATE
    
#     output_list.append(sigma_z)

# #plot
# plt.plot(lambda_list, output_list, 'o-')
# plt.xlabel("λ")
# plt.ylabel("<σz>")
# plt.savefig("plots/figure5.png")
#plt.show()


#main loop (FIGURE 6)
time_list = [0.00, 0.25, 0.50, 0.75, 1.00, 1.25, 1.50, 1.75, 2.00]
output_list =[]
exact_vals = []
simulator = AerSimulator()

for t in time_list:
    qc = QuantumCircuit(4)
    phi = phi_calculation(qc, 1.8)
    set_intial_time(qc, 1.8, phi, time=t)
    U_dis(qc, 1.8, 4, 1)
    
    qc.measure_all()
    
    qc = transpile(qc, simulator)
    test = simulator.run(qc, shots=1024)
    output = test.result()
    output_dict = output.get_counts()
    
    exact_sigma_z = analytic_solution(1.8, t)
    exact_vals.append(exact_sigma_z)

    sigma_z = sum(c*sum(1 if i=='0' else -1 for i in s) for s,c in output_dict.items()) / ( sum(output_dict.values())*4 )
    output_list.append(sigma_z)

#plot
plt.plot(time_list, exact_vals, 'b-', label="exact", color="green")
plt.plot(time_list, output_list, 'bo--', label="quantum sim", color="green")

plt.xlabel("time")
plt.ylabel("<σz>")
plt.title("λ = 1.8")
plt.legend()
plt.savefig("plots/figure6_0.5_new.png")
#plt.show()


#------------------------------------#


# qc.draw(output="mpl")
# plt.show()

# qc.measure_all()
# simulator = AerSimulator()
# qc = transpile(qc, simulator)
# test = simulator.run(qc, shots=10)
# output = test.result()
# print(output)
# counts = output.get_counts(qc)
# print(counts)
# plot_histogram(counts)



'''
- make sure circuit is correct
- figure out calculations for sigma z

- ask for data from paper
'''


