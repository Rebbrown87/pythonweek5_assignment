# Parent Class: QuantumComputer
class QuantumComputer:
    def __init__(self, name, qubits, manufacturer):
        self.name = name
        self.qubits = qubits
        self.manufacturer = manufacturer

    # Method: Display system details
    def show_specs(self):
        return f"{self.name} by {self.manufacturer} with {self.qubits} qubits."

    # Method: Run a simple quantum algorithm
    def run_algorithm(self, algorithm):
        return f"Running {algorithm} on {self.name} with {self.qubits} qubits."

    # Method: Upgrade qubits
    def upgrade(self, extra_qubits):
        self.qubits += extra_qubits
        return f"{self.name} upgraded! Now has {self.qubits} qubits."


# Child Class: QuantumSimulator (inherits from QuantumComputer)
class QuantumSimulator(QuantumComputer):
    def __init__(self, name, qubits, manufacturer, simulation_speed):
        super().__init__(name, qubits, manufacturer)  # Inherit base attributes
        self.simulation_speed = simulation_speed

    # Overriding method (Polymorphism)
    def show_specs(self):
        return f"{self.name} Simulator by {self.manufacturer} ({self.qubits} virtual qubits, Speed: {self.simulation_speed}x)."

    # New method specific to simulators
    def simulate(self, problem):
        return f"Simulating {problem} on {self.name} with {self.simulation_speed}x speed."


# Creating objects
qc1 = QuantumComputer("IBM Quantum Eagle", 127, "IBM")
qc2 = QuantumSimulator("Qiskit Aer", 32, "IBM", 50)

# Using methods
print(qc1.show_specs())
print(qc1.run_algorithm("Shor's Algorithm"))
print(qc2.show_specs())
print(qc2.simulate("Quantum Fourier Transform"))
