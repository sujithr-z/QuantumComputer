from qiskit import QuantumCircuit   
from  qiskit_aer import AerSimulator

qc = QuantumCircuit.from_qasm_file(r"D:\quatum-Computer\quantum_cft_hackton\search.qasm")
print(qc.draw('text'))

sim = AerSimulator()
result = sim.run(shots=1024).result()
counts = result.get_counts()


