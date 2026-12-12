# Hi, I'm James 👋

**Research Engineer / Research Scientist • Machine Learning • GPU Computing • Computational Physics**

I design neural networks and optimisers for quantum many-body problems, and build the GPU-accelerated software that makes them scale, using **PyTorch, JAX, Julia and CUDA**. Most recently, I helped scale a quantum simulation package from 24 to 44 qubits, cutting runtimes from months to hours.

📍 **Open to Research Engineer and Research Scientist roles in the UK.** [Message me on LinkedIn](https://linkedin.com/in/james-wt-keeble)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-james--wt--keeble-0077B5?style=flat&logo=linkedin&logoColor=white)](https://linkedin.com/in/james-wt-keeble)
[![Google Scholar](https://img.shields.io/badge/Scholar-210%2B_Citations-4285F4?style=flat&logo=googlescholar&logoColor=white)](https://scholar.google.com/citations?user=XednZsIAAAAJ&hl=en)

## 🏆 Highlights

- **Scaling from 24 to 44 qubits** — co-authored a high-performance simulation package to estimate the quantum resources of wavefunctions in the computational basis, leading the native GPU-acceleration architecture
  - Developed custom **CUDA.jl kernels** and re-engineered the **MCMC sampling scheme**, extending tractable systems from 24 to 44 qubits and the sampled basis from 10⁵ to 10⁹ states (10,000×)
  - Cut runtimes from **months to hours**
  - *Status: proprietary for now; open-source release planned upon publication of the corresponding research article*
- **PyTorch Pace-Setter Award 2023** — awarded by the [PyTorch Foundation](https://pytorch.org/ecosystem/contributor-awards-2023/#:~:text=PYTORCH%20PACE%2DSETTER,James%20Keeble) for "Excellence in High-Level Activity and Contributions"
- **Among the first applications of ML to nuclear structure (2019)** — published in peer-reviewed journals and presented at international conferences across Europe and the US
- **210+ citations** | h-index 6 | i10-index 5 ([Google Scholar](https://scholar.google.com/citations?user=XednZsIAAAAJ&hl=en), December 2026)

## 📌 Featured Projects

### 🔬 [Second-Order Optimisation for Neural Quantum States](https://github.com/jwtkeeble/second-order-optimization-NQS)

Faster, more stable training for neural networks that solve quantum many-body problems. Built with **PyTorch**.

- Improved the scaling and update direction of **KFAC**, substantially increasing performance at negligible extra cost
- Co-developed **Decisional Gradient Descent**, a game-theory-based optimiser that beat every KFAC variant tested on stability, accuracy and convergence speed in a continuous-system test case

📄 [Paper](https://doi.org/10.1098/rsta.2024.0057)

### ⚛️ [Machine Learning the Deuteron](https://github.com/jwtkeeble/machine-learning-the-deuteron)

One of the first applications of machine learning to nuclear structure. Built with **PyTorch**.

- Solved for the deuteron's ground state with a neural network of only **24 parameters**
- Reached a binding energy within **0.1%** of exact results

📄 [Paper](https://www.sciencedirect.com/science/article/pii/S0370269320305463)

### 🧲 [Neural Quantum States for Atomic Nuclei](https://arxiv.org/abs/2603.28646)

Testing what makes a quantum state hard for a neural network to learn. Built with **JAX, Equinox, Optax and Orbax**.

- Built neural-network representations of the ground states of medium-mass nuclei
- Found that states with greater non-stabiliserness ("quantum magic") are systematically harder to learn

📄 [Paper](https://arxiv.org/abs/2603.28646)

## 📄 Select Publications

[Full list on Google Scholar](https://scholar.google.com/citations?user=XednZsIAAAAJ&hl=en)

**Research areas:** machine learning • theoretical nuclear physics • quantum information science

- Keeble, J. W. T., Robin, C. E. P., Rocco, F., and Savage, M. J. ["Features of Non-Local Quantum Correlations in Nuclei."](https://arxiv.org/abs/2611.08776) arXiv:2611.08776 (2026).
- Keeble, J. W. T., Lovato, A., and Robin, C. E. P. ["Neural Quantum States in Non-Stabilizer Regimes: Benchmarks with Atomic Nuclei."](https://arxiv.org/abs/2603.28646) arXiv:2603.28646 (2026).
- Brökemeier, F., Hengstenberg, S. M., Keeble, J. W. T., Robin, C. E. P., Rocco, F., and Savage, M. J. ["Quantum magic and multipartite entanglement in the structure of nuclei."](https://doi.org/10.1103/PhysRevC.111.034317) *Physical Review C* 111, 034317 (2025). **70+ citations**
- Drissi, M., Keeble, J. W. T., Rozalén Sarmiento, J., and Rios, A. ["Second-order optimization strategies for neural network quantum states."](https://doi.org/10.1098/rsta.2024.0057) *Philosophical Transactions of the Royal Society A* 382, 20240057 (2024).
- Keeble, J. W. T., Drissi, M., Rojo-Francàs, A., Juliá-Díaz, B., and Rios, A. ["Machine learning one-dimensional spinless trapped fermionic systems with neural-network quantum states."](https://doi.org/10.1103/PhysRevA.108.063320) *Physical Review A* 108, 063320 (2023).
- Keeble, J. W. T., and Rios, A. ["Machine learning the deuteron."](https://www.sciencedirect.com/science/article/pii/S0370269320305463) *Physics Letters B* 809, 135743 (2020). **90 citations**

## 💼 Experience

| Role | Organisation | Period |
|---|---|---|
| Independent Researcher | In collaboration with Universität Bielefeld | 2026 – present |
| Postdoctoral Researcher | Universität Bielefeld, Germany | 2024 – 2026 |
| Doctoral Researcher | University of Surrey, UK | 2018 – 2023 |
| Research Intern | Texas A&M Cyclotron Institute, USA | 2017 |

## 🛠️ Tech Stack

**Machine Learning**

![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat&logo=pytorch&logoColor=white)
![JAX](https://img.shields.io/badge/JAX-A8B9CC?style=flat&logo=google&logoColor=white)
![Equinox](https://img.shields.io/badge/Equinox-8A2BE2?style=flat)
![Optax](https://img.shields.io/badge/Optax-FF6F00?style=flat)
![Orbax](https://img.shields.io/badge/Orbax-4CAF50?style=flat)

**Languages**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Julia](https://img.shields.io/badge/Julia-9558B2?style=flat&logo=julia&logoColor=white)
![CUDA](https://img.shields.io/badge/CUDA-76B900?style=flat&logo=nvidia&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?style=flat&logo=gnubash&logoColor=white)

**Systems and Tools**

![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat&logo=linux&logoColor=black)
![Git](https://img.shields.io/badge/Git-F05032?style=flat&logo=git&logoColor=white)
![SLURM](https://img.shields.io/badge/SLURM-HPC-0078D4?style=flat)
![CI](https://img.shields.io/badge/CI%2FCD-GitHub_Actions-2088FF?style=flat&logo=githubactions&logoColor=white)

---

*Hiring for a Research Engineer or Research Scientist role in the UK? [Get in touch on LinkedIn](https://linkedin.com/in/james-wt-keeble).*
