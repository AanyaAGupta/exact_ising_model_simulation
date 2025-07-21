from qiskit import QuantumCircuit
from qiskit.circuit.library import QFT, QFTGate
import matplotlib.pyplot as plt
from numpy import *
import numpy as np

qc = QuantumCircuit(4)
qc.qubits
# print(qc)

def fSWAP(register: QuantumCircuit, q1: int, q2: int):
    register.swap(q1, q2)
    register.cz(q1, q2)

#fSWAP(qc, 0, 1)

# print(qc)
# qc.draw(output="mpl")
# plt.show()

# qft_gate = QFT(num_qubits=2).to_gate()
inverse_qft_gate = QFT(num_qubits=2, inverse=True).to_gate()
# qc.compose(inverse_qft_gate)

def fourier_transform(circuit: QuantumCircuit, q1: int, q2: int):
    circuit.append(inverse_qft_gate, [q1, q2])

#fourier_transform(qc, 0,1)
# print(qc)

def theta_calc(n: int, k: int, lambda_val: float):
    numerator = lambda_val - np.cos((2 * np.pi * k) / n)
    denominator = np.sqrt(numerator**2 + (np.sin((2*np.pi*k) / n)**2))
    
    return np.arccos(numerator/denominator)


def bogoliubov(circuit: QuantumCircuit, q1:int, q2: int, theta: float):
    circuit.x(q2)
    circuit.cx(q2, q1)
    circuit.crx(theta, q1, q2)
    circuit.cx(q2, q1)
    circuit.x(q2)
    
theta = theta_calc(4, 1, 1.0)
#bogoliubov(qc, 0, 1, theta)
#print(qc)
bogoliubov(qc, 0, 1, theta)
fourier_transform(qc, 0, 1)
fourier_transform(qc, 2, 3)
fSWAP(qc, 1, 2)
fourier_transform(qc, 0, 1)
fourier_transform(qc, 2, 3)
fSWAP(qc, 1, 2)
print(qc)

qc.draw(output="mpl")
plt.show()


'''
-figure out what needs to be inverse in our implementation
-mess around with different values of lambda
-make sure our actual circuit is correct
-start with the correct initual states as outlined in 2.4
'''