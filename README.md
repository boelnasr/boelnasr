<h1 align="center">Hi, I'm Abo El Nasr 👋</h1>

<p align="center">
  <b>Robotics engineer working on manipulator kinematics, dynamics, motion planning, and learning-based control.</b><br>
  I build open-source tooling that makes the math of robot arms usable — fast, differentiable, and reproducible.
</p>

<p align="center">
  <a href="https://github.com/boelnasr/ManipulaPy"><img alt="ManipulaPy" src="https://img.shields.io/badge/main%20project-ManipulaPy-orange?style=flat-square"></a>
  <a href="https://pypi.org/project/ManipulaPy/"><img alt="PyPI" src="https://img.shields.io/pypi/v/ManipulaPy?style=flat-square&label=pypi%3A%20ManipulaPy"></a>
  <a href="https://manipulapy.readthedocs.io/"><img alt="Docs" src="https://img.shields.io/badge/docs-readthedocs-blue?style=flat-square"></a>
  <img alt="Location" src="https://img.shields.io/badge/based%20in-Germany-informational?style=flat-square">
</p>

---

## 🤖 What I work on

- **Robot manipulators end to end** — screw-theory kinematics, rigid-body dynamics, trajectory planning, and control, implemented from first principles rather than wrapped from a black box.
- **Differentiable & GPU-accelerated robotics** — the same kinematics/dynamics running on NumPy, CuPy, PyTorch, and JAX, so `∂FK/∂θ` and `∂(inverse dynamics)/∂θ` come from autodiff instead of finite differences.
- **Learning for motion** — physics-informed neural networks and multi-agent reinforcement learning applied to inverse kinematics, forward dynamics, and trajectory generation.
- **Tooling that closes the loop to ROS 2** — CAD assemblies to URDF packages, MoveIt 2 integration, PyBullet simulation, and stereo-vision perception.

**Currently:** extending ManipulaPy's differentiable backends, growing `cad2urdf` toward ML-based kinematic-skeleton extraction, and studying visual servoing.
**Open to collaborating on:** swarm robotics, motion planning, and differentiable simulation.

---

## 🚀 Featured projects

### [ManipulaPy](https://github.com/boelnasr/ManipulaPy) · `Python` · [PyPI](https://pypi.org/project/ManipulaPy/) · [Docs](https://manipulapy.readthedocs.io/)

A modern, GPU-accelerated Python package covering the **full manipulator stack** behind one consistent API — kinematics, dynamics, control, planning, simulation, and perception share the same `SerialManipulator` / `ManipulatorDynamics` objects.

- Inverse kinematics with four strategies (damped least-squares, SQP, TRAC-IK, multi-start robust solve)
- Control suite: PID, computed-torque, adaptive, robust, Kalman filtering, Ziegler–Nichols auto-tuning
- Singularity & manipulability analysis, Monte-Carlo workspaces, potential-field planning
- CUDA kernels that auto-engage on problem size — 40×+ on trajectory generation, 100×+ on inverse dynamics
- Native NumPy 2.0-compatible URDF parser with `package://` / ROS package discovery, plus **25 bundled robots** (UR, Fanuc, KUKA, Kinova, Franka, UFactory, Robotiq, ABB)
- Optional stereo vision + YOLO obstacle detection and DBSCAN clustering
- CI across Python 3.9–3.12, coverage reporting, and a paper under review at [JOSS](https://joss.theoj.org/)

### [manipulapy-pinn](https://github.com/boelnasr/manipulapy-pinn) · `Python` · `PyTorch`

**Physics-informed neural networks for robot manipulators**, with ManipulaPy as the ground truth for every physics term — no hand-derived approximations.

| Task | What it learns | Physics signal |
|---|---|---|
| Forward dynamics | q̈ = f<sub>θ</sub>(q, q̇, τ) | Equation-of-motion residual against true M(q), C(q,q̇), g(q) |
| Inverse kinematics | q = h<sub>θ</sub>(target pose) | FK residual differentiated live through ManipulaPy's forward kinematics |
| Trajectory | q<sub>θ</sub>(t), a whole trajectory | EOM residual through a trained dynamics surrogate, collocation-style |

Trades a per-query iterative solve for a one-time training cost and instant, differentiable inference — with a benchmark script that reports the trade-off honestly rather than claiming the PINN "wins".

### [cad2urdf](https://github.com/boelnasr/CAD_TO_URDF) · `Python` · `PyQt6/VTK`

Converts **CAD assemblies into ROS 2-ready URDF packages**. Takes STL/OBJ plus a YAML joint description, or reads a STEP/IGES assembly's named parts, poses, and conservative joint hypotheses directly. Emits a complete `ament_cmake` package — URDF, meshes, `package.xml`, `CMakeLists.txt`, launch file, and RViz config — with inertia auto-computed from mesh geometry and validated through ManipulaPy's URDF parser. Ships a CLI, a PyQt6/VTK GUI with a joint editor, and an MCP server. **v1.0.0, 385 tests passing.**

### [ManipulaPy-ROS](https://github.com/boelnasr/ManipulaPy-ROS) · `C++` / `Python` · `ROS 2 Humble`

MoveIt 2-style integration exposing ManipulaPy's kinematics, dynamics, and singularity/manipulability analysis as reusable ROS 2 components — including a `kinematics::KinematicsBase` plugin so ManipulaPy can serve as MoveIt 2's IK provider. *(Design phase; scaffolding public.)*

### [IK_RL](https://github.com/boelnasr/IK_RL) · `Python` · `PyTorch` · `PyBullet`

**Multi-agent PPO for inverse kinematics** — one actor per joint with a centralized critic, trained in PyBullet on a KUKA IIWA. Implements GAE, per-joint learning rates and clip parameters, dynamic difficulty adjustment during training, and best-model checkpointing on joint-error performance.

### [CFRP_NASA_regression](https://github.com/boelnasr/CFRP_NASA_regression) · `MATLAB`

Neural-network regression on NASA carbon-fibre composite fatigue data to recover **S–N curves and remaining useful life** per layup, with a dedicated evaluation script for fit quality and overfitting diagnostics.

<details>
<summary><b>More work</b></summary>

- [**Moder_Robotics_CW**](https://github.com/boelnasr/Moder_Robotics_CW) — Modern Robotics coursework: screw theory, kinematics, and mobile-manipulation control in Python
- [**Kinematics_of_Robots_and_Mechanisms**](https://github.com/boelnasr/Kinematics_of_Robots_and_Mechanisms) / [**Robot_dynamics**](https://github.com/boelnasr/Robot_dynamics) / [**edx_AMR**](https://github.com/boelnasr/edx_AMR) — MATLAB and C++ studies in mechanism kinematics, rigid-body dynamics, and autonomous mobile robots
- [**NTI_Course_work**](https://github.com/boelnasr/NTI_Course_work) / [**AER-1**](https://github.com/boelnasr/AER-1) / [**c_course**](https://github.com/boelnasr/c_course) — embedded C: drivers, microcontroller peripherals, and bare-metal firmware
- [**industrial-protocol-guides**](https://github.com/boelnasr/industrial-protocol-guides) — notes on industrial fieldbus and automation protocols
- [**training_win_app**](https://github.com/boelnasr/training_win_app) — a small web app, [live on Vercel](https://training-win-app.vercel.app)

</details>

---

## 🛠️ Tech

**Languages** — Python · C/C++ · MATLAB · CMake

**Robotics** — ROS 2 (Humble) · MoveIt 2 · PyBullet · URDF/xacro · V-REP/CoppeliaSim · screw theory & SE(3)

**ML / numerical** — PyTorch · JAX · CuPy · Numba/CUDA · NumPy · SciPy · scikit-learn · Ultralytics YOLO · OpenCV

**Engineering** — pytest · GitHub Actions CI · Sphinx/ReadTheDocs · packaging & PyPI releases · Docker/devcontainers

---

## 📊 GitHub

<p align="center">
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=boelnasr&show_icons=true&hide_border=true&include_all_commits=true&count_private=true">
  <img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=boelnasr&layout=compact&hide_border=true&langs_count=8">
</p>

---

## 📫 Reach me

- Email — [aboelnasr1997@gmail.com](mailto:aboelnasr1997@gmail.com)
- GitHub — [@boelnasr](https://github.com/boelnasr)
- Issues and discussions on any of the repos above are always welcome.

<!---
boelnasr/boelnasr is a ✨ special ✨ repository because its `README.md` (this file) appears on your GitHub profile.
You can click the Preview link to take a look at your changes.
--->
