# James Keeble

**Research Engineer / Research Scientist • Machine Learning • GPU Computing • Computational Physics**

I design neural networks and optimisers for quantum many-body problems, and build the GPU-accelerated software that makes them scale, using **PyTorch, JAX, Julia and CUDA.jl**. Most recently, I helped scale a quantum simulation package from 24 to 44 qubits, cutting runtimes from months to hours.

**Open to Research Engineer and Research Scientist roles in the UK.** [Message me on LinkedIn](https://linkedin.com/in/james-wt-keeble)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-1F2937?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyBmaWxsPSJ3aGl0ZSIgcm9sZT0iaW1nIiB2aWV3Qm94PSIwIDAgMjQgMjQiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI%2BPHBhdGggZD0iTTIwLjQ0NyAyMC40NTJoLTMuNTU0di01LjU2OWMwLTEuMzI4LS4wMjctMy4wMzctMS44NTItMy4wMzctMS44NTMgMC0yLjEzNiAxLjQ0NS0yLjEzNiAyLjkzOXY1LjY2N0g5LjM1MVY5aDMuNDE0djEuNTYxaC4wNDZjLjQ3Ny0uOSAxLjYzNy0xLjg1IDMuMzctMS44NSAzLjYwMSAwIDQuMjY3IDIuMzcgNC4yNjcgNS40NTV2Ni4yODZ6TTUuMzM3IDcuNDMzYy0xLjE0NCAwLTIuMDYzLS45MjYtMi4wNjMtMi4wNjUgMC0xLjEzOC45Mi0yLjA2MyAyLjA2My0yLjA2MyAxLjE0IDAgMi4wNjQuOTI1IDIuMDY0IDIuMDYzIDAgMS4xMzktLjkyNSAyLjA2NS0yLjA2NCAyLjA2NXptMS43ODIgMTMuMDE5SDMuNTU1VjloMy41NjR2MTEuNDUyek0yMi4yMjUgMEgxLjc3MUMuNzkyIDAgMCAuNzc0IDAgMS43Mjl2MjAuNTQyQzAgMjMuMjI3Ljc5MiAyNCAxLjc3MSAyNGgyMC40NTFDMjMuMiAyNCAyNCAyMy4yMjcgMjQgMjIuMjcxVjEuNzI5QzI0IC43NzQgMjMuMiAwIDIyLjIyMiAwaC4wMDN6Ii8%2BPC9zdmc%2B)](https://linkedin.com/in/james-wt-keeble)
[![Website](https://img.shields.io/badge/Website-1F2937?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSJ3aGl0ZSIgc3Ryb2tlLXdpZHRoPSIyIj48Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSIxMCIvPjxlbGxpcHNlIGN4PSIxMiIgY3k9IjEyIiByeD0iNC41IiByeT0iMTAiLz48cGF0aCBkPSJNMiAxMmgyMCIvPjwvc3ZnPg%3D%3D)](https://jwtkeeble.github.io)
[![CV](https://img.shields.io/badge/CV-1F2937?style=for-the-badge&logo=readme&logoColor=white)](https://jwtkeeble.github.io/cv/)
[![Google Scholar](https://img.shields.io/badge/Google_Scholar-1F2937?style=for-the-badge&logo=googlescholar&logoColor=white)](https://scholar.google.com/citations?user=XednZsIAAAAJ&hl=en)
[![ORCID](https://img.shields.io/badge/ORCID-1F2937?style=for-the-badge&logo=orcid&logoColor=white)](https://orcid.org/0000-0002-6248-929X)

## Highlights

- **Scaling from 24 to 44 qubits:** co-authored a high-performance simulation package to estimate the quantum resources of wavefunctions in the computational basis, leading the native GPU-acceleration architecture
  - Developed custom **CUDA.jl kernels** and re-engineered the **MCMC sampling scheme**, extending the sampled basis from 10⁵ to 10¹⁰ states (100,000×)
  - *Status: proprietary for now; open-source release planned upon publication of the corresponding research article*
- **Multi-GPU simulations:** built multi-GPU neural-network simulations of atomic nuclei in **JAX** as a postdoctoral researcher
- **PyTorch Pace-Setter Award 2023:** awarded by the [PyTorch Foundation](https://pytorch.org/ecosystem/contributor-awards-2023/#:~:text=PYTORCH%20PACE%2DSETTER,James%20Keeble) for "Excellence in High-Level Activity and Contributions"
- **210+ citations**, h-index 6, i10-index 5 ([Google Scholar](https://scholar.google.com/citations?user=XednZsIAAAAJ&hl=en), December 2026)

## Experience

| Role | Organisation | Period |
|---|---|---|
| Independent Researcher | In collaboration with Universität Bielefeld | 2026 – present |
| Postdoctoral Researcher | Universität Bielefeld, Germany | 2024 – 2026 |
| Doctoral Researcher (PhD, Theoretical Physics) | University of Surrey, UK | 2018 – 2023 |
| Research Intern | Texas A&M Cyclotron Institute, USA | 2017 |

## Featured Projects

### [Second-Order Optimisation for Neural Quantum States](https://github.com/jwtkeeble/second-order-optimization-NQS)

Faster, more stable training for neural networks that solve quantum many-body problems. Built with **PyTorch**.

- Improved the scaling and update direction of **KFAC**, an approximate second-order optimiser, substantially increasing performance at negligible extra cost
- Co-developed **Decisional Gradient Descent**, a game-theory-based optimiser that beat every KFAC variant tested on stability, accuracy and convergence speed in a continuous-system test case

[Read the paper](https://doi.org/10.1098/rsta.2024.0057) (*Philosophical Transactions of the Royal Society A*, 2024)

### [Machine Learning the Deuteron](https://github.com/jwtkeeble/machine-learning-the-deuteron)

Among the first applications of machine learning to nuclear structure (2019), presented at international conferences across Europe and the US. Built with **PyTorch**.

- Solved for the deuteron's ground state with a neural network of only **24 parameters**
- Reached a binding energy within **0.1%** of exact results

[Read the paper](https://www.sciencedirect.com/science/article/pii/S0370269320305463) (*Physics Letters B*, 2020; **90 citations**)

### Neural Quantum States for Atomic Nuclei

Testing what makes a quantum state hard for a neural network to learn. Built with **JAX, Equinox, Optax and Orbax**.

- Built neural-network representations of the ground states of medium-mass nuclei
- Found that states with greater non-stabiliserness ("quantum magic") are systematically harder to learn

[Read the paper](https://arxiv.org/abs/2603.28646) (arXiv, 2026)

## Technical Skills

| Area | Tools |
|---|---|
| Machine learning | PyTorch, JAX, Equinox, Optax, Orbax |
| Languages and GPU | Python, Julia, CUDA.jl, Bash |
| Systems and tools | Linux, Git, SLURM (HPC), GitHub Actions (CI/CD) |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/languages-dark.svg">
  <img alt="Languages by code size across selected public and private repositories" src="assets/languages-light.svg">
</picture>

<sub>Across selected public and private repositories.</sub>

## Other Publications

**Research areas:** machine learning, theoretical nuclear physics, quantum information science

- Keeble, J. W. T., Robin, C. E. P., Rocco, F., and Savage, M. J. ["Features of Non-Local Quantum Correlations in Nuclei."](https://arxiv.org/abs/2611.08776) arXiv:2611.08776 (2026).
- Brökemeier, F., Hengstenberg, S. M., Keeble, J. W. T., Robin, C. E. P., Rocco, F., and Savage, M. J. ["Quantum magic and multipartite entanglement in the structure of nuclei."](https://doi.org/10.1103/PhysRevC.111.034317) *Physical Review C* 111, 034317 (2025). **70+ citations**
- Keeble, J. W. T., Drissi, M., Rojo-Francàs, A., Juliá-Díaz, B., and Rios, A. ["Machine learning one-dimensional spinless trapped fermionic systems with neural-network quantum states."](https://doi.org/10.1103/PhysRevA.108.063320) *Physical Review A* 108, 063320 (2023). [Code](https://github.com/jwtkeeble/SpinlessFermions)

[Full publication list on Google Scholar](https://scholar.google.com/citations?user=XednZsIAAAAJ&hl=en)
