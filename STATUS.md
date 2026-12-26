---
name: PhysicsNeMo starter
summary: Set-up files for NVIDIA PhysicsNeMo, nothing built with it yet.
state: template
updated: 2026-12-26
next: Nothing here. The smoke network lives in fluid-upres-ml and uses plain PyTorch.
---
# Status

A container file, a requirements list and a script that checks the installation, from March 2026. Nothing was trained here. The network work went on in
[fluid-upres-ml](https://github.com/physixtential/fluid-upres-ml) (private), branch `claude/next-2027`. This repository can be archived.

If PhysicsNeMo becomes worth it later, for a large network on several graphics cards, `Detail` in `upres/net.py` there is the model to move over.
