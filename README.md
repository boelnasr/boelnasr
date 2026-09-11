<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg" />
  <img src="assets/header.svg" width="100%" alt="boelnasr — robot manipulators, kinematics, dynamics, control" />
</picture>

<p>Robot manipulators · Differentiable robotics · Physics-informed learning</p>

</div>

<img src="https://raw.githubusercontent.com/boelnasr/ManipulaPy/main/docs/source/_static/gifs/pick_and_place.gif" align="right" width="380" alt="Franka Panda picking a cube and placing it at a new pose"/>

## About

I build open-source tooling that makes the math of robot arms usable — fast, differentiable, and reproducible. Most of it grows out of one project: [**ManipulaPy**](https://github.com/boelnasr/ManipulaPy), a full manipulator stack, and the research and tools built on top of it.

Classical solvers handle physical constraints by construction. Learned models trade a per-query solve for a one-time training cost. I work on both, and on the tooling that gets a robot from a CAD file to a running ROS 2 node.

<br clear="right"/>

| | |
|:--|:--|
| **Manipulators end to end** | Screw-theory kinematics, rigid-body dynamics, trajectory planning, and control implemented from first principles |
| **Differentiable and GPU-accelerated** | The same math across NumPy, CuPy, PyTorch, and JAX, with autodiff through PyTorch and JAX for derivatives such as `∂FK/∂θ` |
| **Learning for motion** | Physics-informed networks and multi-agent RL for inverse kinematics, dynamics, and trajectory generation |
| **Closing the loop to ROS 2** | CAD assemblies to URDF packages, MoveIt 2 integration, PyBullet simulation, stereo-vision perception |

---

## Featured projects

<a href="https://github.com/boelnasr/ManipulaPy">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/card-manipulapy-dark.svg" />
    <img src="assets/card-manipulapy.svg" width="588" alt="ManipulaPy — robotics library" />
  </picture>
</a>

The full manipulator stack behind one API: kinematics, dynamics, control, planning, simulation, and perception, with GPU acceleration for larger workloads.

[Repository](https://github.com/boelnasr/ManipulaPy) · [PyPI](https://pypi.org/project/ManipulaPy/) · [Documentation](https://manipulapy.readthedocs.io/)

<a href="https://github.com/boelnasr/manipulapy-pinn">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/card-pinn-dark.svg" />
    <img src="assets/card-pinn.svg" width="588" alt="manipulapy-pinn — physics-informed learning" />
  </picture>
</a>

Physics-informed networks for robot motion: forward dynamics uses precomputed ManipulaPy physics terms, inverse kinematics differentiates through live forward kinematics, and trajectory training uses a learned dynamics surrogate.

[Repository](https://github.com/boelnasr/manipulapy-pinn) · PyTorch · Forward dynamics · Inverse kinematics · Trajectories

<a href="https://github.com/boelnasr/CAD_TO_URDF">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/card-cad2urdf-dark.svg" />
    <img src="assets/card-cad2urdf.svg" width="588" alt="cad2urdf — CAD to robot descriptions" />
  </picture>
</a>

CAD assemblies to ROS 2-ready URDF packages, with STEP/IGES import, geometry-based joint inference, and inertia from meshes. Available through a CLI, a PyQt6/VTK GUI, and an MCP server.

[Repository](https://github.com/boelnasr/CAD_TO_URDF) · Python · ROS 2 · URDF

<a href="https://github.com/boelnasr/IK_RL">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/card-ikrl-dark.svg" />
    <img src="assets/card-ikrl.svg" width="588" alt="IK_RL — reinforcement learning for inverse kinematics" />
  </picture>
</a>

Multi-agent PPO for inverse kinematics: one actor per joint, a centralized critic, and dynamic training difficulty, using PyTorch and PyBullet.

[Repository](https://github.com/boelnasr/IK_RL) · PyTorch · MAPPO · PyBullet

<details open>
<summary><b>ManipulaPy — the full manipulator stack, one API</b></summary>
<br>

> [`boelnasr/ManipulaPy`](https://github.com/boelnasr/ManipulaPy) · [PyPI](https://pypi.org/project/ManipulaPy/) · [Documentation](https://manipulapy.readthedocs.io/) · paper under review at [JOSS](https://joss.theoj.org/)

Kinematics, dynamics, control, planning, simulation, and perception all share the same `SerialManipulator` and `ManipulatorDynamics` objects — one consistent API instead of six libraries glued together.

<table>
<tr>
<td width="50%" valign="top">

**Solvers and control**

- Inverse kinematics — damped least-squares, SQP, TRAC-IK, and a multi-start robust solve behind one interface
- Control suite — PID, computed-torque, adaptive, robust, Kalman filtering, Ziegler–Nichols auto-tuning
- Singularity and manipulability analysis, Monte-Carlo workspaces, potential-field planning

</td>
<td width="50%" valign="top">

**Engineering**

- CUDA kernels that engage on problem size — 40×+ on trajectories, 100×+ on inverse dynamics
- Native NumPy 2.0 URDF parser with `package://` and ROS package discovery
- 25 bundled robots — UR, Fanuc, KUKA, Kinova, Franka, UFactory, Robotiq, ABB
- CI across Python 3.9–3.12, coverage reporting, lightweight numerical core (NumPy, SciPy, Matplotlib, Numba, and Pillow)

</td>
</tr>
</table>

<div align="center">

<img width="24%" src="https://raw.githubusercontent.com/boelnasr/ManipulaPy/main/docs/source/_static/gifs/pick_and_place.gif" alt="Franka Panda pick and place"/>
<img width="24%" src="https://raw.githubusercontent.com/boelnasr/ManipulaPy/main/docs/source/_static/gifs/joint_trajectory.gif" alt="Quintic joint trajectory"/>
<img width="24%" src="https://raw.githubusercontent.com/boelnasr/ManipulaPy/main/docs/source/_static/gifs/ee_path.gif" alt="End-effector path"/>
<img width="24%" src="https://raw.githubusercontent.com/boelnasr/ManipulaPy/main/docs/source/_static/gifs/workspace.gif" alt="Monte-Carlo reachable workspace"/>

<sub>Pick and place · Trajectory planning · Forward kinematics · Workspace analysis — every frame rendered from the live API</sub>

</div>

</details>

<details open>
<summary><b>manipulapy-pinn — physics-informed networks for manipulators</b></summary>
<br>

> [`boelnasr/manipulapy-pinn`](https://github.com/boelnasr/manipulapy-pinn) · Python · PyTorch

Physics signals are grounded in ManipulaPy, with a different training path for each task: precomputed dynamics terms, live differentiable forward kinematics, or a learned dynamics surrogate.

| Task | What it learns | Physics signal |
|:--|:--|:--|
| **Forward dynamics** | q̈ = f<sub>θ</sub>(q, q̇, τ) | Equation-of-motion residual using M(q), C(q,q̇), and g(q) precomputed through ManipulaPy; gradients flow through the network prediction |
| **Inverse kinematics** | q = h<sub>θ</sub>(target pose) | FK residual differentiated live through ManipulaPy's forward kinematics |
| **Trajectory** | q<sub>θ</sub>(t), a whole trajectory | EOM residual through a trained dynamics surrogate, collocation-style |

Trades a per-query iterative solve for a one-time training cost and instant, differentiable inference — with a benchmark script that reports the trade-off honestly rather than claiming the PINN wins.

</details>

<details open>
<summary><b>cad2urdf — CAD assemblies to ROS 2 packages</b></summary>
<br>

> [`boelnasr/CAD_TO_URDF`](https://github.com/boelnasr/CAD_TO_URDF) · v1.0.0 · 385 tests green

Takes STL/OBJ plus a YAML joint description — or reads a STEP/IGES assembly's named parts, poses, and conservative joint hypotheses directly — and emits a complete `ament_cmake` package: URDF, meshes, `package.xml`, `CMakeLists.txt`, launch file, RViz config. Inertia is computed from mesh geometry against a material density and validated through ManipulaPy's URDF parser.

Three front-ends over the same core: a CLI, a PyQt6/VTK GUI with an interactive joint editor, and an MCP server.

</details>

<details>
<summary><b>IK_RL · ManipulaPy-ROS · CFRP_NASA_regression</b></summary>
<br>

**[IK_RL](https://github.com/boelnasr/IK_RL)** · PyTorch, PyBullet — Multi-agent PPO for inverse kinematics: one actor per joint with a centralized critic, trained on a KUKA IIWA. Implements GAE, per-joint learning rates and clip parameters, dynamic difficulty adjustment during training, and best-model checkpointing on joint-error performance.

**[ManipulaPy-ROS](https://github.com/boelnasr/ManipulaPy-ROS)** · ROS 2 Humble, MoveIt 2 — MoveIt 2-style integration exposing ManipulaPy's kinematics, dynamics, and manipulability analysis as reusable ROS 2 components, including a `kinematics::KinematicsBase` plugin so ManipulaPy can serve as MoveIt 2's IK provider. *(Design phase; scaffolding public.)*

**[CFRP_NASA_regression](https://github.com/boelnasr/CFRP_NASA_regression)** · MATLAB — Neural-network regression on NASA carbon-fibre composite fatigue data to recover S–N curves and remaining useful life per layup, with a dedicated script for fit quality and overfitting diagnostics.

</details>

<details>
<summary><b>More work</b></summary>
<br>

- **[Moder_Robotics_CW](https://github.com/boelnasr/Moder_Robotics_CW)** — Modern Robotics coursework: screw theory, kinematics, and mobile-manipulation control in Python
- **[Kinematics_of_Robots_and_Mechanisms](https://github.com/boelnasr/Kinematics_of_Robots_and_Mechanisms)** · **[Robot_dynamics](https://github.com/boelnasr/Robot_dynamics)** · **[edx_AMR](https://github.com/boelnasr/edx_AMR)** — MATLAB and C++ studies in mechanism kinematics, rigid-body dynamics, and autonomous mobile robots
- **[NTI_Course_work](https://github.com/boelnasr/NTI_Course_work)** · **[AER-1](https://github.com/boelnasr/AER-1)** · **[c_course](https://github.com/boelnasr/c_course)** — embedded C: drivers, microcontroller peripherals, bare-metal firmware
- **[industrial-protocol-guides](https://github.com/boelnasr/industrial-protocol-guides)** — notes on industrial fieldbus and automation protocols
- **[training_win_app](https://github.com/boelnasr/training_win_app)** — a small web app, [live on Vercel](https://training-win-app.vercel.app)

</details>

---

## By the numbers

- **25 robot models** bundled with ManipulaPy, across eight robot manufacturers.
- **4 array backends:** NumPy, CuPy, PyTorch, and JAX; autodiff via PyTorch and JAX.
- **4 inverse-kinematics strategies:** DLS, SQP, TRAC-IK, and multi-start.
- **3 physics-informed learning tasks:** forward dynamics, inverse kinematics, and trajectories.

---

## Toolbox

- **Languages:** Python, C, C++, MATLAB, CMake.
- **Robotics:** ROS 2 Humble, MoveIt 2, PyBullet, URDF / xacro, CoppeliaSim, screw theory / SE(3).
- **Numerical & learning:** NumPy, SciPy, CUDA / Numba, CuPy, PyTorch, JAX, scikit-learn, OpenCV / YOLO.
- **Engineering:** pytest, GitHub Actions, Sphinx / Read the Docs, Docker, Linux, PyPI.

---

## Get in touch

Issues, discussions, and pull requests on any repository above are welcome — especially around swarm robotics, motion planning, and differentiable simulation.

[Email me](mailto:aboelnasr1997@gmail.com) · [LinkedIn](https://www.linkedin.com/in/mohamed-aboelnasr)

`aboelnasr1997@gmail.com`

<!---
boelnasr/boelnasr is a special repository: its README.md appears on the GitHub profile.

Profile SVG artwork is generated by assets/generate_assets.py with transparent
backgrounds and paired light/dark palettes. The picture elements above select
the dark variants; the default images support light mode and basic viewers.
Robot demo GIFs are served from the ManipulaPy repository.
Regenerate with: python3 assets/generate_assets.py
--->
