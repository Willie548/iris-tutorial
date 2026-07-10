# 1. Installation & Requirements

**IRIS (Interactive Research viewer for Integrated Spatiomics)** is a lightweight, high-performance spatial biology environment designed for the interactive visualization and topological analysis of multiplexed immunofluorescence (mIF) and highly multiplexed imaging data.

Built on top of `napari`, IRIS leverages a Python-based scientific stack to perform real-time cellular neighborhood extraction, pairwise spatial enrichment, and morphological computations.

## System Requirements

IRIS processes high-resolution multiplexed arrays and large single-cell datasets. The following hardware specifications are recommended for optimal performance:

* **Operating System:** Windows 10/11, macOS (Intel or Apple Silicon), or Linux (Ubuntu 20.04+).
* **CPU:** Multi-core processor (8+ cores recommended for parallel KD-Tree computations).
* **RAM:** 16 GB minimum (32 GB+ highly recommended for whole-slide multi-channel TIFFs).
* **Hardware Acceleration:** CPU processing is fully supported. However, IRIS includes automatic detection for hardware accelerators (NVIDIA CUDA or Apple Silicon MPS) via PyTorch to accelerate specific matrix operations in the compute engine.

## Python Dependencies

IRIS requires **Python 3.9 to 3.11**. We strongly recommend installing IRIS inside a dedicated virtual environment (such as `conda` or `venv`) to prevent dependency conflicts with other computational biology pipelines.

### Core Libraries

The spatial topological analytics and visualization engine relies on the following ecosystem:

* **Visualization & UI:** `napari`, `qtpy`, `PyQt5` (or `PySide2`), `matplotlib`, `seaborn`
* **Data Manipulation & I/O:** `numpy`, `pandas`, `tifffile`
* **Spatial & Morphological Math:** `scipy`, `scikit-image`
* **Clustering & Machine Learning:** `scikit-learn` (for K-Means mapping), `leidenalg`, `igraph` (for graph-based Leiden community detection)
* *(Optional)* **Hardware Acceleration:** `torch`

## Installation Guide

### Step 1: Clone the Repository

Clone the IRIS and navigate into the project directory:

```bash
git clone https://github.com/Willie548/IRIS.git
cd IRIS
```

### Step 2: Create a Virtual Environment

Using **Conda** (recommended):

```bash
conda create -n iris python=3.10
conda activate iris
```

If **Conda** has not been initialized in the shell, run:

```bash
conda init zsh   # macOS (zsh)
conda init bash  # bash shells
```

Alternatively, using `pip`:

```bash
# Mac OS
python3.10 -m venv iris
source iris/bin/activate

# Windows
py -3.10 -m venv .venv
iris\Scripts\activate
```

### Step 3: Install IRIS Dependencies

Install the required packages using `pip`.

```bash
pip install -r requirements.txt
```

### Step 4: Install PyTorch (Optional)

IRIS can optionally use PyTorch for hardware acceleration.

For the appropriate installation command for user's operating system and CUDA version, refer to the official PyTorch installation instructions: <https://pytorch.org/get-started/locally/>

### Step 5: Launch IRIS

Start the application:

```bash
python main.py
```

> Upon successful execution, the Napari viewer will initialize with the custom IRIS dock widgets (**Control**, **Legend**, **Markers**, **Neighborhoods**, **Interaction**, and **Comparison**) tabified on the right-hand panel.
