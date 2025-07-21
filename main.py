
from qiskit import QuantumCircuit
from qiskit.circuit.library import QFT, QFTGate
import matplotlib.pyplot as plt

qc = QuantumCircuit(2)
qc.qubits
print(qc)

def fSWAP(register: QuantumCircuit, q1: int, q2: int):
    register.swap(q1, q2)
    register.cz(q1, q2)

fSWAP(qc, 0, 1)

print(qc)
qc.draw(output="mpl")
plt.show()

# qft_gate = QFT(num_qubits=2).to_gate()
inverse_qft_gate = QFT(num_qubits=2, inverse=True).to_gate()
# qc.compose(inverse_qft_gate)

def fourier_transform(circuit: QuantumCircuit, q1: int, q2: int):
    circuit.append(inverse_qft_gate, [q1, q2])

fourier_transform(qc, 0,1)
print(qc)

#def bogoliubov():
    
    