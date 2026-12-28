# The transfer tensor method: An analytical study case

**Marcel Morillas-Rozas, Alberto López-García, Gonzalo Reina Rivero, Jianshu Cao and Javier Cerrillo**  
The Journal of Chemical Physics **165**, 054108 (2026) · [DOI 10.1063/5.0340784](https://doi.org/10.1063/5.0340784)

[Final article at AIP](https://doi.org/10.1063/5.0340784) · [Open preprint PDF](https://arxiv.org/pdf/2603.08458) · [Original notebook](TTM_Plots.ipynb) · [Independent verification](verify_memory.py)

The version of record is hosted by AIP under an exclusive publishing license. The arXiv manuscript is identified separately.

## From recorded dynamics to future evolution

The paper studies how a discrete transfer tensor differs from a sampled continuous memory kernel in an exactly solvable open quantum system. The distinction matters when a simulation can store only a finite history.

### Original figure notebook

The authors' [Zenodo deposit](https://zenodo.org/records/23056805) contains **TTM_Plots.ipynb**. The notebook is unchanged. Its plots use NumPy, Matplotlib and a TeX installation with amsmath and physics. See the deposit for attribution and terms. The original notebook and the independent example below serve different purposes.

### Portable numerical check

Run **python verify_memory.py** with Python 3.11 or later. No external dependencies are needed. The example constructs scalar transfer coefficients recursively from the first 80 steps of the resonant underdamped coherence and predicts 80 additional steps. The dimensionless step is 0.25. The script reports maximum absolute error on the unseen interval only.

| Damping ratio | 1 step of memory | 8 steps | 80 steps |
| ---: | ---: | ---: | ---: |
| 0.2 | 0.07854 | 0.01191 | 0.00002752 |
| 0.5 | 0.09492 | 0.00001889 | 9.90 × 10⁻¹¹ |
| 0.8 | 0.1060 | 5.33 × 10⁻⁸ | 4.74 × 10⁻¹⁶ |

These numbers come from the standalone example. They are not quoted paper results. The check covers one coherence component and does not validate every channel or figure.
