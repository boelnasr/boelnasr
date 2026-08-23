<div align="center">

<img src="assets/header.svg" width="100%" alt="boelnasr — robotics, manipulator dynamics, differentiable simulation"/>

<img src="assets/typing.svg" width="92%" alt="Screw theory, from first principles. Kinematics to dynamics to planning to control. Differentiable robotics on NumPy, CuPy, PyTorch, JAX. Physics-informed networks for robot motion. CAD to URDF to ROS 2, end to end."/>

</div>

<img src="https://raw.githubusercontent.com/boelnasr/ManipulaPy/main/docs/source/_static/gifs/ur5_pick_motion.gif" align="right" width="360" alt="UR5 executing a quintic-timed reach trajectory in PyBullet"/>

## About

I build **open-source tooling that makes the math of robot arms usable** — fast, differentiable, and reproducible. Most of my work lives in one place: [**ManipulaPy**](https://github.com/boelnasr/ManipulaPy), a full manipulator stack, and the projects that grew out of it.

```yaml
focus:      manipulator kinematics · dynamics · motion planning · control
approach:   first principles, not black-box wrappers
stack:      Python · C/C++ · CUDA · ROS 2 · PyTorch/JAX
currently:  differentiable backends · CAD→URDF automation · visual servoing
open to:    swarm robotics · motion planning · differentiable simulation
reach me:   aboelnasr1997@gmail.com
```

<br clear="right"/>

|  | What that means in practice |
|:--:|:--|
| 🦾 | **Manipulators end to end** — screw-theory kinematics, rigid-body dynamics, trajectory planning, and control implemented from scratch |
| ⚡ | **Differentiable & GPU-accelerated** — the same math across four array backends, so `∂FK/∂θ` comes from autodiff, not finite differences |
| 🧠 | **Learning for motion** — physics-informed networks and multi-agent RL for inverse kinematics, dynamics, and trajectory generation |
| 🔧 | **Closing the loop to ROS 2** — CAD assemblies → URDF packages, MoveIt 2 integration, PyBullet simulation, stereo-vision perception |

<img src="assets/divider.svg" width="100%" alt=""/>

## Featured projects

<div align="center">

<a href="https://github.com/boelnasr/ManipulaPy"><img src="assets/card-manipulapy.svg" width="49%" alt="ManipulaPy"/></a>
<a href="https://github.com/boelnasr/manipulapy-pinn"><img src="assets/card-pinn.svg" width="49%" alt="manipulapy-pinn"/></a>
<a href="https://github.com/boelnasr/CAD_TO_URDF"><img src="assets/card-cad2urdf.svg" width="49%" alt="cad2urdf"/></a>
<a href="https://github.com/boelnasr/IK_RL"><img src="assets/card-ikrl.svg" width="49%" alt="IK_RL"/></a>

</div>

<details open>
<summary><b>🏆 &nbsp;ManipulaPy — the full manipulator stack, one API</b></summary>
<br>

> [`boelnasr/ManipulaPy`](https://github.com/boelnasr/ManipulaPy) · [PyPI](https://pypi.org/project/ManipulaPy/) · [Documentation](https://manipulapy.readthedocs.io/) · paper under review at [JOSS](https://joss.theoj.org/)

Kinematics, dynamics, control, planning, simulation, and perception all share the same `SerialManipulator` / `ManipulatorDynamics` objects — one consistent API instead of six libraries glued together.

<table>
<tr>
<td width="50%" valign="top">

**Solvers &amp; control**

- Inverse kinematics — damped least-squares, SQP, TRAC-IK, and a multi-start robust solve behind one interface
- Control suite — PID, computed-torque, adaptive, robust, Kalman filtering, Ziegler–Nichols auto-tuning
- Singularity &amp; manipulability analysis, Monte-Carlo workspaces, potential-field planning

</td>
<td width="50%" valign="top">

**Engineering**

- CUDA kernels that auto-engage on problem size — **40×+** trajectories, **100×+** inverse dynamics
- Native NumPy 2.0 URDF parser with `package://` and ROS package discovery
- **25 bundled robots** — UR · Fanuc · KUKA · Kinova · Franka · UFactory · Robotiq · ABB
- CI across Python 3.9–3.12, coverage reporting, layered zero-dependency core

</td>
</tr>
</table>

<div align="center">

<img width="24%" src="https://raw.githubusercontent.com/boelnasr/ManipulaPy/main/docs/source/_static/gifs/pick_and_place.gif" alt="Franka Panda pick and place"/>
<img width="24%" src="https://raw.githubusercontent.com/boelnasr/ManipulaPy/main/docs/source/_static/gifs/joint_trajectory.gif" alt="Quintic joint trajectory"/>
<img width="24%" src="https://raw.githubusercontent.com/boelnasr/ManipulaPy/main/docs/source/_static/gifs/ee_path.gif" alt="End-effector path"/>
<img width="24%" src="https://raw.githubusercontent.com/boelnasr/ManipulaPy/main/docs/source/_static/gifs/workspace.gif" alt="Monte-Carlo reachable workspace"/>

<sub><b>Pick &amp; place</b> · <b>Trajectory planning</b> · <b>Forward kinematics</b> · <b>Workspace analysis</b> — every frame rendered from the live API</sub>

</div>

</details>

<details open>
<summary><b>🧠 &nbsp;manipulapy-pinn — physics-informed networks for manipulators</b></summary>
<br>

> [`boelnasr/manipulapy-pinn`](https://github.com/boelnasr/manipulapy-pinn) · `Python` · `PyTorch`

ManipulaPy is the ground truth for **every** physics term — no hand-derived approximations anywhere in the loss functions.

| Task | What it learns | Physics signal |
|:--|:--|:--|
| **Forward dynamics** | q̈ = f<sub>θ</sub>(q, q̇, τ) | Equation-of-motion residual against true M(q), C(q,q̇), g(q) |
| **Inverse kinematics** | q = h<sub>θ</sub>(target pose) | FK residual differentiated *live* through ManipulaPy's forward kinematics |
| **Trajectory** | q<sub>θ</sub>(t), a whole trajectory | EOM residual through a trained dynamics surrogate, collocation-style |

Trades a per-query iterative solve for a one-time training cost and instant, differentiable inference — with a benchmark script that reports the trade-off honestly rather than claiming the PINN "wins".

</details>

<details open>
<summary><b>🔩 &nbsp;cad2urdf — CAD assemblies → ROS 2 packages</b></summary>
<br>

> [`boelnasr/CAD_TO_URDF`](https://github.com/boelnasr/CAD_TO_URDF) · v1.0.0 · 385 tests green

Takes STL/OBJ plus a YAML joint description — or reads a **STEP/IGES assembly's** named parts, poses, and conservative joint hypotheses directly — and emits a complete `ament_cmake` package: URDF, meshes, `package.xml`, `CMakeLists.txt`, launch file, RViz config. Inertia is auto-computed from mesh geometry against a material density and validated through ManipulaPy's URDF parser.

Three front-ends over the same core: a **CLI**, a **PyQt6/VTK GUI** with an interactive joint editor, and an **MCP server**.

</details>

<details>
<summary><b>🕹️ &nbsp;IK_RL · ManipulaPy-ROS · CFRP_NASA_regression</b></summary>
<br>

**[IK_RL](https://github.com/boelnasr/IK_RL)** · `PyTorch` `PyBullet` — **Multi-agent PPO for inverse kinematics**: one actor per joint with a centralized critic, trained on a KUKA IIWA. Implements GAE, per-joint learning rates and clip parameters, dynamic difficulty adjustment during training, and best-model checkpointing on joint-error performance.

**[ManipulaPy-ROS](https://github.com/boelnasr/ManipulaPy-ROS)** · `ROS 2 Humble` `MoveIt 2` — MoveIt 2-style integration exposing ManipulaPy's kinematics, dynamics, and manipulability analysis as reusable ROS 2 components, including a `kinematics::KinematicsBase` plugin so ManipulaPy can serve as MoveIt 2's IK provider. *(Design phase; scaffolding public.)*

**[CFRP_NASA_regression](https://github.com/boelnasr/CFRP_NASA_regression)** · `MATLAB` — Neural-network regression on NASA carbon-fibre composite fatigue data to recover **S–N curves and remaining useful life** per layup, with a dedicated script for fit quality and overfitting diagnostics.

</details>

<details>
<summary><b>📚 &nbsp;More work</b></summary>
<br>

- **[Moder_Robotics_CW](https://github.com/boelnasr/Moder_Robotics_CW)** — Modern Robotics coursework: screw theory, kinematics, and mobile-manipulation control in Python
- **[Kinematics_of_Robots_and_Mechanisms](https://github.com/boelnasr/Kinematics_of_Robots_and_Mechanisms)** · **[Robot_dynamics](https://github.com/boelnasr/Robot_dynamics)** · **[edx_AMR](https://github.com/boelnasr/edx_AMR)** — MATLAB and C++ studies in mechanism kinematics, rigid-body dynamics, and autonomous mobile robots
- **[NTI_Course_work](https://github.com/boelnasr/NTI_Course_work)** · **[AER-1](https://github.com/boelnasr/AER-1)** · **[c_course](https://github.com/boelnasr/c_course)** — embedded C: drivers, microcontroller peripherals, bare-metal firmware
- **[industrial-protocol-guides](https://github.com/boelnasr/industrial-protocol-guides)** — notes on industrial fieldbus and automation protocols
- **[training_win_app](https://github.com/boelnasr/training_win_app)** — a small web app, [live on Vercel](https://training-win-app.vercel.app)

</details>

<img src="assets/divider.svg" width="100%" alt=""/>

## By the numbers

<div align="center">
<img src="assets/highlights.svg" width="100%" alt="25 robot models bundled · 4 array backends · 100× faster inverse dynamics · 4 IK solver strategies · 385 tests green in cad2urdf · 3 PINN tasks from one physics source"/>
</div>

<img src="assets/divider.svg" width="100%" alt=""/>

## Toolbox

<div align="center">
<img src="assets/stack.svg" width="100%" alt="Languages: Python, C, C++, MATLAB, CMake. Robotics: ROS 2 Humble, MoveIt 2, PyBullet, URDF/xacro, CoppeliaSim, screw theory and SE(3). ML and numerical: PyTorch, JAX, CUDA/Numba, CuPy, NumPy, SciPy, scikit-learn, OpenCV and YOLO. Engineering: pytest, GitHub Actions, Sphinx/ReadTheDocs, Docker, Linux, PyPI releases."/>
</div>

<img src="assets/divider.svg" width="100%" alt=""/>

## Let's talk

Issues, discussions, and pull requests on any repo above are always welcome — especially around **swarm robotics**, **motion planning**, and **differentiable simulation**.

📫 &nbsp;[aboelnasr1997@gmail.com](mailto:aboelnasr1997@gmail.com) &nbsp;·&nbsp; 🐙 &nbsp;[@boelnasr](https://github.com/boelnasr) &nbsp;·&nbsp; 📖 &nbsp;[ManipulaPy docs](https://manipulapy.readthedocs.io/)

<div align="center">
<img src="assets/footer.svg" width="100%" alt=""/>
</div>

<!---
boelnasr/boelnasr is a ✨ special ✨ repository because its `README.md` (this file) appears on your GitHub profile.
Every graphic above is generated by assets/generate_assets.py and committed to this repo,
so nothing depends on a third-party badge or stats service staying online.
Regenerate with: python3 assets/generate_assets.py
--->
