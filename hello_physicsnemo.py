import torch

try:
    import physicsnemo
    print(f"PhysicsNeMo successfully imported!")
except ImportError:
    print("PhysicsNeMo is not installed or could not be imported. Please check your environment.")
    print("If you are using Modulus, the package has been renamed to 'physicsnemo'.")

if torch.cuda.is_available():
    print(f"CUDA is available. GPU: {torch.cuda.get_device_name(0)}")
else:
    print("CUDA is NOT available. PhysicsNeMo will run on CPU, which may be slow.")

print("Environment is ready for PhysicsNeMo development!")
