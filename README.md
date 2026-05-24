# NeonQuantum ⚛️

Kvant hisoblashni tushunish, o'rganish, kod yozish va loyihalar yaratish kutubxonasi.

## Kalit so'zlar
`quantum`, `qubit`, `superposition`, `entanglement`, `hadamard`, `circuit`, `grover`, `cnot`, `simulate`, `gate`

## O'rnatish
```bash
pip install https://github.com/SuhoPro777/NeonQuantum.git
```

## Ishlatish

```python
from NeonQuantum import NeonQuantum

qc = NeonQuantum(qubits=2, shots=1000)

print(qc.explain("superposition"))
print(qc.explain("entanglement"))

circuit = [
    {"gate": "H", "qubit": 0},
    {"gate": "CNOT", "qubit": 0, "target": 1},
]
result = qc.run(circuit)
print(f"Natijalar: {result['counts']}")

grover = qc.grover_search(n_items=1000, target=42)
print(f"Tezlashtirish: {grover['speedup']}")
print(f"Muvaffaqiyat: {grover['success_probability']*100:.1f}%")
```

## Real misol

```python
from NeonQuantum import NeonQuantum

qc = NeonQuantum(qubits=3, shots=2048)

# Bell holat (maksimal chalkashish)
bell_circuit = [
    {"gate": "H", "qubit": 0},
    {"gate": "CNOT", "qubit": 0, "target": 1},
]

result = qc.run(bell_circuit)
print("Bell holat natijasi:")
for state, count in result['counts'].items():
    prob = count / result['shots'] * 100
    print(f"  |{state}>: {prob:.1f}%")

# Grover izlash
search = qc.grover_search(1000000, target=777)
print(f"\nMillion elementdan izlash:")
print(f"  Klassik: {search['classical_avg']} qadam")
print(f"  Grover: {search['iterations']} qadam")
```
