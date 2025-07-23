from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import QFT, QFTGate
import matplotlib.pyplot as plt
#from numpy import *
import numpy as np
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
from qiskit.quantum_info import Statevector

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
    inverse_fourier_transform(circuit, 0, 1, 1)
    inverse_fourier_transform(circuit, 2, 3, 0)
    fSWAP(circuit, 1, 2)
    inverse_fourier_transform(circuit, 0, 1, 0)
    inverse_fourier_transform(circuit, 2, 3, 0)
    fSWAP(circuit, 1, 2)
    #print(circuit)
    
