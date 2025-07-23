from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import QFT, QFTGate
import matplotlib.pyplot as plt
#from numpy import *
import numpy as np
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
from qiskit.quantum_info import Statevector

def set_initial(circuit: QuantumCircuit, lambda_val: float):
    if lambda_val < 1.0:
        circuit.x(3)  # flip qubit-3 for |0001⟩

def fSWAP(register: QuantumCircuit, q1: int, q2: int):
    register.swap(q1, q2)
    register.cz(q1, q2)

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
    

def theta_calc(n, k, lambda_val):
    angle = 2 * np.pi * k / n
    cos_k = np.cos(angle)
    sin_k = np.sin(angle)

    numerator = lambda_val - cos_k
    denominator = np.sqrt((lambda_val - cos_k)**2 + sin_k**2)

    if np.isclose(denominator, 0):
        # Special case: exactly zero — define θ manually
        return 0.0  # or π if you know it corresponds to a full flip

    val = numerator / denominator
    val = np.clip(val, -1.0, 1.0)  # Prevent numerical overflows

    return np.arccos(val)

def bogoliubov(circuit: QuantumCircuit, q1:int, q2: int, theta: float):
    circuit.x(q2)
    circuit.cx(q2, q1)
    circuit.crx(theta, q1, q2)
    circuit.cx(q2, q1)
    circuit.x(q2)

def inverse_bogoliubov(circuit: QuantumCircuit, q1: int, q2: int, theta: float):
    if np.isclose(theta, 0.0):
        return  # skip gate entirely — it's just identity

    circuit.x(q2)
    circuit.cx(q2, q1)
    circuit.crx(-theta, q1, q2)
    circuit.cx(q2, q1)
    circuit.x(q2)
    
def U_dis(circuit: QuantumCircuit, lambda_val: float, n: int, k: int):
    #phi = phi_calculation(qc, lam)
    #set_intial_time(qc, lam, phi, time=0)
    theta = theta_calc(n, k, lambda_val)
    theta0 = theta_calc(n, 0, lambda_val)
    inverse_bogoliubov(circuit, 0, 1, theta)
    inverse_bogoliubov(circuit, 2, 3, theta0)
    inverse_fourier_transform(circuit, 0, 1, 1)
    inverse_fourier_transform(circuit, 2, 3, 0)
    fSWAP(circuit, 1, 2)
    inverse_fourier_transform(circuit, 0, 1, 0)
    inverse_fourier_transform(circuit, 2, 3, 0)
    fSWAP(circuit, 1, 2)
    #print(circuit)
    
