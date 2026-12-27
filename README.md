# 🌍 Gaversin — Zero-Dependency Haversine Calculator

![Python](https://shields.io)
![Dependencies](https://shields.io)
![License](https://shields.io)

A pure-Python implementation of the **Haversine formula** for calculating the great-circle distance (in kilometers) between two geographic coordinates on Earth.

Unlike standard implementations, this project does **not** import Python's `math` module or any external libraries—all trigonometric, inverse trigonometric, and square root functions are built from scratch.

---

## ✨ Features

* **Zero external dependencies:** Runs on standard Python 3 without `import math`.
* **Custom numerical math engine:**
  * `sin(x)` — 15-term Taylor series expansion with 2π periodicity reduction.
  * `cos(x)` — Phase-shift identity \(\cos(x) = \sin\left(\frac{\pi}{2} - x\right)\).
  * `arcsin(x)` — Iterative root-finding via Newton's method.
  * `sqrt(x)` — Fractional exponentiation (`x ** 0.5`).
* **Single-function encapsulation:** All math helpers live inside `gaversin()`, making it easy to drop into any script or homework project.

---

## 📐 Mathematical Formula

Given two points with latitudes S₁, S₂ and longitudes D₁, D₂ (converted from degrees to radians), the distance L is calculated as:

\[a = \sin^2\left(\frac{\Delta S}{2}\right) + \cos(S_1) \cdot \cos(S_2) \cdot \sin^2\left(\frac{\Delta D}{2}\right)\]

\[L = d_{\text{Earth}} \cdot \arcsin\left(\sqrt{a}\right)\]

Where:
* Δ S = S₂ - S₁ — difference in latitude (radians)
* Δ D = D₂ - D₁ — difference in longitude (radians)
* \(d_{\text{Earth}} = 6371 \times 2 = 12\,742\text{ km}\) — mean diameter of the Earth

---

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com
cd gaversin
```

### 2. Import and run
```python
from gaversin import gaversin

# Moscow (55.7558° N, 37.6173° E) -> Saint Petersburg (59.9343° N, 30.3351° E)
distance = gaversin(55.7558, 59.9343, 37.6173, 30.3351)
print(f"Distance: {distance:.2f} km")
# Output: Distance: 634.43 km
```

---

## 📖 API Reference

### `gaversin(S1, S2, D1, D2)`

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `S1` | `float` | Latitude of the first point (decimal degrees) |
| `S2` | `float` | Latitude of the second point (decimal degrees) |
| `D1` | `float` | Longitude of the first point (decimal degrees) |
| `D2` | `float` | Longitude of the second point (decimal degrees) |

**Returns:** `float` — Great-circle distance between the two points in **kilometers**.

---

## 📂 Project Structure

```text
gaversin/
├── gaversin.py   # Main implementation of the gaversin() function
└── README.md     # Project documentation
```

---

## 📄 License

This project is licensed under the MIT License — free to use, modify, and distribute.
