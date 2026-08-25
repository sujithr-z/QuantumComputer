'''
# Session 04/03/2026 
    we will create two qubits and apply :
    1. put the first qubit in superposition using hadamard gate
    2. make it entangled with the second qubit using CNOT gate
    3. measure both qubits and print the results
'''

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

qc=QuantumCircuit(2,2) # create a quantum circuit with 2 qubits and 2 classical bits    

qc.h(0) # apply hadamard gate to the first qubit
qc.cx(0,1) # apply CNOT gate with the first qubit as control and the second qubit as target
qc.measure_all() # measure all qubits and store the results in classical bits

#let create a simulator and run the circuit
simulator=AerSimulator() # create a simulator
result=simulator.run(qc,shots=1024).result() # run the circuit on the simulator with 1024 shots
counts=result.get_counts() # get the counts of the results
print(counts) # print the counts