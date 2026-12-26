# PhysicsNeMo Getting Started

> Nothing was built here. The smoke network lives in [fluid-upres-ml](https://github.com/physixtential/fluid-upres-ml) (private). See `STATUS.md`.

This repository provides a template for getting started with **NVIDIA PhysicsNeMo** (formerly NVIDIA Modulus), a framework for building, training, and fine-tuning Physics-Informed Neural Networks (PINNs) and Physics AI models.

## Getting Started

You can run PhysicsNeMo either locally via Python/Pip or using the official NVIDIA Docker container.

### Option 1: Using Docker (Recommended)

NVIDIA provides pre-configured Docker containers for PhysicsNeMo which come with all dependencies (PyTorch, CUDA, etc.) pre-installed.

1. Build the Docker container:
   ```bash
   docker build -t my-physicsnemo-env .
   ```
2. Run the container:
   ```bash
   docker run --gpus all -it --rm -v $(pwd):/workspace/project -p 8888:8888 my-physicsnemo-env
   ```
3. Open the Jupyter Lab URL provided in the terminal to start experimenting.

### Option 2: Local Python Environment

If you prefer to install it locally (preferably in a virtual environment like `venv` or `conda`):

1. Create and activate a virtual environment.
2. Install the requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the example script:
   ```bash
   python hello_physicsnemo.py
   ```

## Resources

- [NVIDIA PhysicsNeMo Documentation](https://docs.nvidia.com/deeplearning/physicsnemo/user_guide/index.html)
- [NVIDIA PhysicsNeMo GitHub](https://github.com/NVIDIA/physicsnemo)
