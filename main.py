from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import QFT, QFTGate
import matplotlib.pyplot as plt
from numpy import *
import numpy as np
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
from qiskit.quantum_info import Statevector

qc = QuantumCircuit(4)
qc.qubits
# print(qc)

lambda_value = 1.0
def set_initial(register: QuantumCircuit, lambda_val: float):
    if(lambda_val < 1):
        qc.x(3)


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
    numerator = lambda_val - np.cos((2 * np.pi * k) / n)
    denominator = np.sqrt(numerator**2 + (np.sin((2*np.pi*k) / n)**2))
    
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
    
theta = theta_calc(4, 1, 0.8)
#bogoliubov(qc, 0, 1, theta)
#print(qc)
inverse_bogoliubov(qc, 0, 1, theta)
inverse_fourier_transform(qc, 0, 1, 1)
inverse_fourier_transform(qc, 2, 3, 0)
fSWAP(qc, 1, 2)
inverse_fourier_transform(qc, 0, 1, 0)
inverse_fourier_transform(qc, 2, 3, 0)
fSWAP(qc, 1, 2)
print(qc)

qc.draw(output="mpl")
plt.show()

qc.measure_all()
simulator = AerSimulator()
qc = transpile(qc, simulator)
test = simulator.run(qc, shots=10)
output = test.result()
print(output)
counts = output.get_counts(qc)
print(counts)
plot_histogram(counts)

'''
-figure out what needs to be inverse in our implementation
-mess around with different values of lambda
-make sure our actual circuit is correct
-start with the correct initual states as outlined in 2.4
'''