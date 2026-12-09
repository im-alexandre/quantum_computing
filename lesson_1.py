import os
import sys

import matplotlib.pyplot as plt
import qiskit
import qiskit_aer
import qiskit_ibm_runtime
from load_dotenv import load_dotenv
from qiskit import QuantumCircuit
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
from qiskit.visualization import plot_histogram
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime import QiskitRuntimeService
from qiskit_ibm_runtime import SamplerV2 as Sampler

load_dotenv()
plt.ion()

IBM_API_KEY = os.getenv("IBM_API_KEY")

print("Python:", sys.version.split()[0])
print("qiskit:", qiskit.__version__)
print("qiskit-aer:", qiskit_aer.__version__)
print("qiskit-ibm-runtime:", qiskit_ibm_runtime.__version__)

bell = QuantumCircuit(2)

bell.h(0)
bell.cx(0, 1)
bell.measure_all()
bell.draw("mpl")


def run_circuit_and_get_counts(circuit, backend, shots=1000):
    """
    Runs a quantum circuit on a specified backend and returns the measurement counts.

    Args:
        circuit (QuantumCircuit): The quantum circuit to run.
        backend: The Qiskit backend (real device or simulator).
        shots (int): The number of shots to run the circuit.

    Returns:
        dict: A dictionary of measurement counts.
    """
    pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
    isa_circuit = pm.run(circuit)

    sampler = Sampler(mode=backend)

    job = sampler.run([isa_circuit], shots=shots)
    print("Job ID:", job.job_id(), "| backend:", job.backend().name)
    result = job.result()
    print("QPU usage (s):", job.usage())
    result = job.result()

    return result[0].data.meas.get_counts()


QiskitRuntimeService.save_account(
    channel="ibm_quantum_platform",
    token=IBM_API_KEY,
    overwrite=True,
    set_as_default=True,
)
service = QiskitRuntimeService(channel="ibm_quantum_platform")

# Load saved credentials
service = QiskitRuntimeService()

# Use the least busy backend, or uncomment the loading of a specific backend like "ibm_fez".
backend = service.least_busy(operational=True, simulator=False, min_num_qubits=127)
# backend = service.backend("ibm_fez")
backend = AerSimulator()
print(backend.name)

counts = run_circuit_and_get_counts(bell, backend, shots=1000)
plot_histogram(counts)
