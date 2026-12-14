import math
import os
import numpy as np
from math import gcd, ceil, log2
from fractions import Fraction


from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
from qiskit.circuit.library import UnitaryGate

N = 10403
a = 2

gcd_result = math.gcd(a,N)
Flag_gcd =True
print("factor is : ",gcd_result)

if gcd_result == 1:
    Flag_gcd = True
    print("we got lucky")
else:
    Flag_gcd =False

def Quantum_period_finding(a,N):
    pass

r = Quantum_period_finding(a,N)
print("period is : ",r)



