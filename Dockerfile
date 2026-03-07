# Use the official NVIDIA PhysicsNeMo container as the base
FROM nvcr.io/nvidia/physicsnemo/physicsnemo:24.10

# Set working directory
WORKDIR /workspace/project

# Copy the current directory contents into the container
COPY . /workspace/project

# Install additional requirements if needed
# RUN pip install -r requirements.txt

# Default command to start a jupyter lab
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--allow-root", "--no-browser"]