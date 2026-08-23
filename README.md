<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:0b1b3a,50:1e5f9e,100:00c2c7&height=200&section=header&text=boelnasr&fontSize=70&fontColor=ffffff&fontAlignY=32&desc=Robotics%20%C2%B7%20Manipulator%20Dynamics%20%C2%B7%20Differentiable%20Simulation&descAlignY=54&descSize=18&animation=fadeIn" alt="banner"/>

<a href="https://github.com/boelnasr">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=22&duration=3200&pause=900&color=00C2C7&center=true&vCenter=true&width=760&lines=Screw+theory%2C+from+first+principles.;Kinematics+%E2%86%92+Dynamics+%E2%86%92+Planning+%E2%86%92+Control.;Differentiable+robotics+on+NumPy%2C+CuPy%2C+PyTorch%2C+JAX.;Physics-informed+networks+for+robot+motion.;CAD+%E2%86%92+URDF+%E2%86%92+ROS+2%2C+end+to+end." alt="typing"/>
</a>

<br/>

<a href="https://github.com/boelnasr/ManipulaPy"><img src="https://img.shields.io/badge/Main_project-ManipulaPy-FF6B35?style=for-the-badge&logo=github&logoColor=white"/></a>
<a href="https://pypi.org/project/ManipulaPy/"><img src="https://img.shields.io/pypi/v/ManipulaPy?style=for-the-badge&logo=pypi&logoColor=white&label=PyPI&color=3775A9"/></a>
<a href="https://manipulapy.readthedocs.io/"><img src="https://img.shields.io/badge/Docs-ReadTheDocs-8CA1AF?style=for-the-badge&logo=readthedocs&logoColor=white"/></a>
<a href="https://pepy.tech/project/ManipulaPy"><img src="https://img.shields.io/pypi/dm/ManipulaPy?style=for-the-badge&logo=python&logoColor=white&label=downloads&color=306998"/></a>
<br/>
<img src="https://img.shields.io/badge/Based_in-Germany-1a7f37?style=flat-square&logo=googlemaps&logoColor=white"/>
<a href="mailto:aboelnasr1997@gmail.com"><img src="https://img.shields.io/badge/Email-aboelnasr1997@gmail.com-EA4335?style=flat-square&logo=gmail&logoColor=white"/></a>
<img src="https://komarev.com/ghpvc/?username=boelnasr&style=flat-square&color=00c2c7&label=profile+views"/>

</div>

<img src="https://raw.githubusercontent.com/boelnasr/ManipulaPy/main/docs/source/_static/gifs/ur5_pick_motion.gif" align="right" width="380" alt="UR5 executing a quintic-timed reach trajectory in PyBullet"/>

## 🤖 &nbsp;About

I build **open-source tooling that makes the math of robot arms usable** — fast, differentiable, and reproducible.

```yaml
focus:      manipulator kinematics · dynamics · motion planning · control
approach:   first principles, not black-box wrappers
stack:      Python · C/C++ · CUDA · ROS 2 · PyTorch/JAX
currently:  differentiable backends, CAD→URDF automation, visual servoing
open to:    swarm robotics · motion planning · differentiable simulation
reach me:   aboelnasr1997@gmail.com
```

<br clear="right"/>

<div align="center">

| | What that means in practice |
|:--:|:--|
| 🦾 | **Manipulators end to end** — screw-theory kinematics, rigid-body dynamics, trajectory planning, and control implemented from scratch |
| ⚡ | **Differentiable & GPU-accelerated** — the same math on NumPy, CuPy, PyTorch, and JAX, so `∂FK/∂θ` comes from autodiff, not finite differences |
| 🧠 | **Learning for motion** — physics-informed networks and multi-agent RL for inverse kinematics, dynamics, and trajectory generation |
| 🔧 | **Closing the loop to ROS 2** — CAD assemblies → URDF packages, MoveIt 2 integration, PyBullet simulation, stereo-vision perception |

</div>

<div align="center">
<img width="100%" src="https://capsule-render.vercel.app/api?type=rect&color=0:0b1b3a,100:00c2c7&height=3&section=header"/>
</div>

## 🚀 &nbsp;Featured projects

<div align="center">

<a href="https://github.com/boelnasr/ManipulaPy">
  <img width="49%" src="https://github-readme-stats.vercel.app/api/pin/?username=boelnasr&repo=ManipulaPy&theme=tokyonight&hide_border=true&show_owner=false"/>
</a>
<a href="https://github.com/boelnasr/manipulapy-pinn">
  <img width="49%" src="https://github-readme-stats.vercel.app/api/pin/?username=boelnasr&repo=manipulapy-pinn&theme=tokyonight&hide_border=true&show_owner=false"/>
</a>
<br/>
<a href="https://github.com/boelnasr/CAD_TO_URDF">
  <img width="49%" src="https://github-readme-stats.vercel.app/api/pin/?username=boelnasr&repo=CAD_TO_URDF&theme=tokyonight&hide_border=true&show_owner=false"/>
</a>
<a href="https://github.com/boelnasr/IK_RL">
  <img width="49%" src="https://github-readme-stats.vercel.app/api/pin/?username=boelnasr&repo=IK_RL&theme=tokyonight&hide_border=true&show_owner=false"/>
</a>

</div>

<br/>

<details open>
<summary><h3>🏆 &nbsp;ManipulaPy — the full manipulator stack, one API</h3></summary>

> [`boelnasr/ManipulaPy`](https://github.com/boelnasr/ManipulaPy) · [PyPI](https://pypi.org/project/ManipulaPy/) · [Docs](https://manipulapy.readthedocs.io/) · paper under review at [JOSS](https://joss.theoj.org/)

A modern, GPU-accelerated Python package where kinematics, dynamics, control, planning, simulation, and perception all share the same `SerialManipulator` / `ManipulatorDynamics` objects.

<table>
<tr>
<td width="50%" valign="top">

**🎯 Solvers & control**
- Inverse kinematics — damped least-squares, SQP, TRAC-IK, and a multi-start robust solve behind one interface
- Control suite — PID, computed-torque, adaptive, robust, Kalman filtering, Ziegler–Nichols auto-tuning
- Singularity & manipulability analysis, Monte-Carlo workspaces, potential-field planning

</td>
<td width="50%" valign="top">

**⚙️ Engineering**
- CUDA kernels that auto-engage on problem size — **40×+** trajectories, **100×+** inverse dynamics
- Native NumPy 2.0 URDF parser with `package://` + ROS discovery
- **25 bundled robots** — UR · Fanuc · KUKA · Kinova · Franka · UFactory · Robotiq · ABB
- CI across Python 3.9–3.12, coverage reporting, layered zero-dependency core

</td>
</tr>
</table>

<div align="center">
<img width="24%" src="https://raw.githubusercontent.com/boelnasr/ManipulaPy/main/docs/source/_static/gifs/pick_and_place.gif" alt="Franka Panda pick and place"/>
<img width="24%" src="https://raw.githubusercontent.com/boelnasr/ManipulaPy/main/docs/source/_static/gifs/joint_trajectory.gif" alt="Quintic joint trajectory"/>
<img width="24%" src="https://raw.githubusercontent.com/boelnasr/ManipulaPy/main/docs/source/_static/gifs/ee_path.gif" alt="End-effector path"/>
<img width="24%" src="https://raw.githubusercontent.com/boelnasr/ManipulaPy/main/docs/source/_static/gifs/workspace.gif" alt="Monte-Carlo workspace"/>
<br/>
<sub><b>Pick & place</b> &nbsp;·&nbsp; <b>Trajectory planning</b> &nbsp;·&nbsp; <b>Forward kinematics</b> &nbsp;·&nbsp; <b>Workspace analysis</b> — all rendered from the live API</sub>
</div>

</details>

<details open>
<summary><h3>🧠 &nbsp;manipulapy-pinn — physics-informed networks for manipulators</h3></summary>

> [`boelnasr/manipulapy-pinn`](https://github.com/boelnasr/manipulapy-pinn) · `Python` · `PyTorch`

ManipulaPy is the ground truth for **every** physics term — no hand-derived approximations anywhere in the loss functions.

<div align="center">

| Task | What it learns | Physics signal |
|:--|:--|:--|
| **Forward dynamics** | q̈ = f<sub>θ</sub>(q, q̇, τ) | Equation-of-motion residual against true M(q), C(q,q̇), g(q) |
| **Inverse kinematics** | q = h<sub>θ</sub>(target pose) | FK residual differentiated *live* through ManipulaPy's forward kinematics |
| **Trajectory** | q<sub>θ</sub>(t), a whole trajectory | EOM residual through a trained dynamics surrogate, collocation-style |

</div>

Trades a per-query iterative solve for a one-time training cost and instant, differentiable inference — with a benchmark script that reports the trade-off honestly rather than claiming the PINN "wins".

</details>

<details open>
<summary><h3>🔩 &nbsp;cad2urdf — CAD assemblies → ROS 2 packages</h3></summary>

> [`boelnasr/CAD_TO_URDF`](https://github.com/boelnasr/CAD_TO_URDF) · ![v1.0.0](https://img.shields.io/badge/v1.0.0-shipped-brightgreen?style=flat-square) ![tests](https://img.shields.io/badge/tests-385%20passed-brightgreen?style=flat-square)

Takes STL/OBJ plus a YAML joint description — or reads a **STEP/IGES assembly's** named parts, poses, and conservative joint hypotheses directly — and emits a complete `ament_cmake` package: URDF, meshes, `package.xml`, `CMakeLists.txt`, launch file, RViz config. Inertia is auto-computed from mesh geometry against a material density and validated through ManipulaPy's URDF parser.

Ships three front-ends: a **CLI**, a **PyQt6/VTK GUI** with an interactive joint editor, and an **MCP server**.

</details>

<details>
<summary><h3>🕹️ &nbsp;IK_RL &nbsp;·&nbsp; ManipulaPy-ROS &nbsp;·&nbsp; CFRP_NASA_regression</h3></summary>

**[IK_RL](https://github.com/boelnasr/IK_RL)** · `PyTorch` `PyBullet` — **Multi-agent PPO for inverse kinematics**: one actor per joint with a centralized critic, trained on a KUKA IIWA. Implements GAE, per-joint learning rates and clip parameters, dynamic difficulty adjustment during training, and best-model checkpointing on joint-error performance.

**[ManipulaPy-ROS](https://github.com/boelnasr/ManipulaPy-ROS)** · `ROS 2 Humble` `MoveIt 2` — MoveIt 2-style integration exposing ManipulaPy's kinematics, dynamics, and manipulability analysis as reusable ROS 2 components, including a `kinematics::KinematicsBase` plugin so ManipulaPy can serve as MoveIt 2's IK provider. *(Design phase; scaffolding public.)*

**[CFRP_NASA_regression](https://github.com/boelnasr/CFRP_NASA_regression)** · `MATLAB` — Neural-network regression on NASA carbon-fibre composite fatigue data to recover **S–N curves and remaining useful life** per layup, with a dedicated script for fit quality and overfitting diagnostics.

</details>

<details>
<summary><h3>📚 &nbsp;More work</h3></summary>

- **[Moder_Robotics_CW](https://github.com/boelnasr/Moder_Robotics_CW)** — Modern Robotics coursework: screw theory, kinematics, and mobile-manipulation control in Python
- **[Kinematics_of_Robots_and_Mechanisms](https://github.com/boelnasr/Kinematics_of_Robots_and_Mechanisms)** · **[Robot_dynamics](https://github.com/boelnasr/Robot_dynamics)** · **[edx_AMR](https://github.com/boelnasr/edx_AMR)** — MATLAB and C++ studies in mechanism kinematics, rigid-body dynamics, and autonomous mobile robots
- **[NTI_Course_work](https://github.com/boelnasr/NTI_Course_work)** · **[AER-1](https://github.com/boelnasr/AER-1)** · **[c_course](https://github.com/boelnasr/c_course)** — embedded C: drivers, microcontroller peripherals, bare-metal firmware
- **[industrial-protocol-guides](https://github.com/boelnasr/industrial-protocol-guides)** — notes on industrial fieldbus and automation protocols
- **[training_win_app](https://github.com/boelnasr/training_win_app)** — a small web app, [live on Vercel](https://training-win-app.vercel.app)

</details>

<div align="center">
<img width="100%" src="https://capsule-render.vercel.app/api?type=rect&color=0:0b1b3a,100:00c2c7&height=3&section=header"/>
</div>

## 🛠️ &nbsp;Toolbox

<div align="center">

**Languages**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![C](https://img.shields.io/badge/C-00599C?style=for-the-badge&logo=c&logoColor=white)
![C++](https://img.shields.io/badge/C++-00599C?style=for-the-badge&logo=cplusplus&logoColor=white)
![MATLAB](https://img.shields.io/badge/MATLAB-FF6F00?style=for-the-badge&logo=mathworks&logoColor=white)
![CMake](https://img.shields.io/badge/CMake-064F8C?style=for-the-badge&logo=cmake&logoColor=white)

**Robotics**

![ROS 2](https://img.shields.io/badge/ROS_2_Humble-22314E?style=for-the-badge&logo=ros&logoColor=white)
![MoveIt](https://img.shields.io/badge/MoveIt_2-0A6EBD?style=for-the-badge&logo=ros&logoColor=white)
![PyBullet](https://img.shields.io/badge/PyBullet-EE4C2C?style=for-the-badge&logo=simpleanalytics&logoColor=white)
![URDF](https://img.shields.io/badge/URDF_/_xacro-5C2D91?style=for-the-badge&logo=xml&logoColor=white)
![CoppeliaSim](https://img.shields.io/badge/CoppeliaSim-1B7F3B?style=for-the-badge&logo=v&logoColor=white)

**ML & numerical**

![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![JAX](https://img.shields.io/badge/JAX-B24BF3?style=for-the-badge&logo=google&logoColor=white)
![CUDA](https://img.shields.io/badge/CUDA_/_Numba-76B900?style=for-the-badge&logo=nvidia&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=for-the-badge&logo=scipy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV_%2B_YOLO-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)

**Engineering**

![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![Sphinx](https://img.shields.io/badge/Sphinx_/_RTD-8CA1AF?style=for-the-badge&logo=readthedocs&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)

</div>

<div align="center">
<img width="100%" src="https://capsule-render.vercel.app/api?type=rect&color=0:0b1b3a,100:00c2c7&height=3&section=header"/>
</div>

## 📊 &nbsp;By the numbers

<div align="center">

<img height="170" src="https://github-readme-stats.vercel.app/api?username=boelnasr&show_icons=true&hide_border=true&include_all_commits=true&count_private=true&theme=tokyonight&rank_icon=github"/>
<img height="170" src="https://github-readme-streak-stats.herokuapp.com/?user=boelnasr&hide_border=true&theme=tokyonight"/>

<img height="170" src="https://github-readme-stats.vercel.app/api/top-langs/?username=boelnasr&layout=compact&hide_border=true&langs_count=8&theme=tokyonight"/>

<img width="94%" src="https://github-profile-trophy.vercel.app/?username=boelnasr&theme=tokyonight&no-frame=true&no-bg=true&margin-w=10&margin-h=10&column=7"/>

<img width="94%" src="https://github-readme-activity-graph.vercel.app/graph?username=boelnasr&theme=tokyo-night&hide_border=true&area=true&custom_title=Contribution%20activity"/>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/boelnasr/boelnasr/output/github-contribution-grid-snake-dark.svg"/>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/boelnasr/boelnasr/output/github-contribution-grid-snake.svg"/>
  <img alt="contribution snake" src="https://raw.githubusercontent.com/boelnasr/boelnasr/output/github-contribution-grid-snake.svg"/>
</picture>

</div>

## 🤝 &nbsp;Let's talk

<div align="center">

Issues, discussions, and PRs on any repo above are always welcome — especially around
**swarm robotics**, **motion planning**, and **differentiable simulation**.

<a href="mailto:aboelnasr1997@gmail.com"><img src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white"/></a>
<a href="https://github.com/boelnasr"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white"/></a>
<a href="https://manipulapy.readthedocs.io/"><img src="https://img.shields.io/badge/Documentation-8CA1AF?style=for-the-badge&logo=readthedocs&logoColor=white"/></a>

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:00c2c7,50:1e5f9e,100:0b1b3a&height=120&section=footer"/>

</div>

<!---
boelnasr/boelnasr is a ✨ special ✨ repository because its `README.md` (this file) appears on your GitHub profile.
You can click the Preview link to take a look at your changes.
--->
