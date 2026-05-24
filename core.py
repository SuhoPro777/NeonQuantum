import math, random, cmath
from typing import Dict, List, Tuple, Optional


class Qubit:
    """Represents a single qubit with alpha/beta amplitudes."""
    def __init__(self, alpha: complex = 1+0j, beta: complex = 0+0j):
        norm = math.sqrt(abs(alpha)**2 + abs(beta)**2)
        self.alpha = alpha / norm
        self.beta = beta / norm

    def measure(self) -> int:
        prob_one = abs(self.beta) ** 2
        result = 1 if random.random() < prob_one else 0
        if result == 0:
            self.alpha, self.beta = 1+0j, 0+0j
        else:
            self.alpha, self.beta = 0+0j, 1+0j
        return result

    def state(self) -> Dict:
        return {"|0>": round(abs(self.alpha)**2, 4), "|1>": round(abs(self.beta)**2, 4)}

    def __repr__(self):
        return f"Qubit({self.alpha:.2f}|0> + {self.beta:.2f}|1>)"


class NeonQuantum:
    """Quantum computing simulation, education, and project toolkit."""

    def __init__(self, qubits: int = 2, shots: int = 1024):
        self.qubits_count = qubits
        self.shots = shots
        self._register: List[Qubit] = [Qubit() for _ in range(qubits)]

    def hadamard(self, qubit_idx: int) -> Qubit:
        """Apply Hadamard gate - creates superposition."""
        q = self._register[qubit_idx]
        new_alpha = (q.alpha + q.beta) / math.sqrt(2)
        new_beta = (q.alpha - q.beta) / math.sqrt(2)
        q.alpha, q.beta = new_alpha, new_beta
        return q

    def pauli_x(self, qubit_idx: int) -> Qubit:
        """Apply Pauli-X (NOT) gate."""
        q = self._register[qubit_idx]
        q.alpha, q.beta = q.beta, q.alpha
        return q

    def cnot(self, control: int, target: int) -> Tuple[Qubit, Qubit]:
        """Apply CNOT gate."""
        ctrl = self._register[control]
        if abs(ctrl.beta) ** 2 > 0.5:
            self.pauli_x(target)
        return self._register[control], self._register[target]

    def measure_all(self) -> List[int]:
        return [q.measure() for q in self._register]

    def run(self, circuit: List[Dict]) -> Dict:
        """Run a quantum circuit defined as list of gates."""
        self._register = [Qubit() for _ in range(self.qubits_count)]
        log = []
        for gate in circuit:
            g = gate.get("gate", "").upper()
            idx = gate.get("qubit", 0)
            if g == "H":
                self.hadamard(idx)
                log.append(f"H({idx})")
            elif g == "X":
                self.pauli_x(idx)
                log.append(f"X({idx})")
            elif g == "CNOT":
                self.cnot(idx, gate.get("target", 1))
                log.append(f"CNOT({idx},{gate.get('target',1)})")
        results = [self.measure_all() for _ in range(self.shots)]
        counts = {}
        for r in results:
            key = "".join(map(str, r))
            counts[key] = counts.get(key, 0) + 1
        return {"circuit": log, "counts": counts, "shots": self.shots, "qubits": self.qubits_count}

    def explain(self, concept: str) -> str:
        concepts = {
            "superposition": "Superpozitsiya: Kvant bit bir vaqtda 0 ham 1 ham bo'la oladi.",
            "entanglement": "Chalkashish: Ikki qubit bir-biriga bog'liq holda o'zgaradi.",
            "interference": "Interferensiya: Kvant to'lqinlarning bir-biriga ta'siri.",
            "decoherence": "Dekoherenlik: Kvant holatining klassik holatga o'tishi.",
            "qubit": "Qubit - kvant bit. Klassik bitdan farqli ravishda superpozitsiyada bo'ladi.",
        }
        return concepts.get(concept.lower(), f"'{concept}' tushunchasi haqida ma'lumot yo'q.")

    def grover_search(self, n_items: int, target: int) -> Dict:
        """Simulate Grover's search algorithm."""
        iterations = max(1, int(math.pi / 4 * math.sqrt(n_items)))
        success_prob = math.sin((2 * iterations + 1) * math.asin(1 / math.sqrt(n_items))) ** 2
        return {
            "n_items": n_items,
            "target": target,
            "iterations": iterations,
            "success_probability": round(success_prob, 4),
            "classical_avg": n_items // 2,
            "speedup": f"O(sqrt({n_items})) vs O({n_items})",
        }

    def state(self) -> List[Dict]:
        return [{"qubit": i, "state": q.state()} for i, q in enumerate(self._register)]
