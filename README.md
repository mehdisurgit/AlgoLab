# AlgoLab

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-In_Development-orange" />
  <img src="https://img.shields.io/badge/License-MIT-green" />
</p>

<p align="center">
  An interactive Python project to explore, understand and visualize algorithms.
</p>

---

## Overview

**AlgoLab** is a small Python project focused on algorithmic learning and experimentation.

It provides interactive tools to explore fundamental computer science concepts, understand algorithm behavior and visualize execution through graphical representations.

## Features

- [x] Complexity analysis
  - Enter custom Python algorithms.
  - Measure execution time for different input sizes.
  - Generate graphical representations using Matplotlib.
- [ ] Recursion visualization
- [ ] Loop invariant analysis

## Preview

*Coming soon.*

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/sayohelloworld/AlgoLab.git
cd AlgoLab
```

**2. Install dependencies**

```bash
py -m pip install matplotlib
```

**3. Run AlgoLab**

```bash
py main.py
```

## Usage

Launch AlgoLab and select a feature from the main menu.

### Complexity Analysis

Enter a Python algorithm directly into the terminal.

Example:

```python
for i in range(n):
    print(i)
```

Type `FIN` on a new line to finish entering your algorithm.

AlgoLab executes the algorithm with different values of `n` and plots the measured execution times.

> [!WARNING]
> The current implementation uses Python's `exec()` function. Only execute trusted code. Execution is not sandboxed.

## Project Structure

```text
AlgoLab/
├── main.py
└── src/
    ├── __init__.py
    ├── complexity.py
    ├── invariants.py
    └── recursion.py
```

## Technologies

- **Python** — Main programming language.
- **Matplotlib** — Data visualization and plotting.
- **time** — Execution time measurements.

## Roadmap

- [x] Interactive CLI menu
- [x] Basic execution time plotting
- [ ] Automatic algorithm analysis
- [ ] Recursion visualization
- [ ] Invariant verification tools
- [ ] Improved graphical interface

## License

This project is licensed under the MIT License.