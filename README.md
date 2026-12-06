# Protein–Ligand Interaction Analysis

### Computational Structural Biology | Molecular Docking | Predictive Toxicology

## Overview

This repository contains Python-based molecular visualization and post-docking analysis scripts, together with archived materials for protein–ligand interaction studies. The primary documented application is the structural investigation of aflatoxin B1 (AFB1) interactions with cytochrome P450 enzymes in the context of VERO-E6 cell bioactivation research.

The scripts use the PyMOL Python API to examine ligand orientations, characterize neighboring amino acid residues, visualize the heme group, and compare docking poses using geometric measurements and previously obtained docking scores.

This work applies established structural modeling, molecular docking, and molecular visualization techniques. It does not propose a new docking algorithm or scoring function.

## Research objectives

- Investigate protein–ligand interactions involving xenobiotic-metabolizing enzymes.
- Examine docking poses and their spatial relationships with protein active sites.
- Support structural interpretation of cytochrome P450–mediated metabolism.
- Provide computational resources for molecular toxicology and structure-based research.

## Repository contents

| File or archive | Description |
| --- | --- |
| `CYP3A4_AFB1.py` | PyMOL visualization and analysis of five docked ligand states, including distance measurements and nearby residue identification. |
| `CYP3A4Resides per mode.py` | State-dependent residue visualization, geometric measurements and reporting of supplied docking scores across 20 modes. |
| `CYP3A4hEMEDISTANCE.py` | Heme–ligand distance analysis and visualization of a selected docking pose based on geometric proximity. |
| `CYP3A4 AND ITS ROLE.docx` | Supporting document concerning CYP3A4. |
| `Docking.zip` | Archived docking materials. |
| `Humandocking.zip` | Archive labeled as human docking materials. |
| `NAT1.zip`, `NAT2.zip` | Archived materials labeled NAT1 and NAT2. |
| `VEROCYP3A7.zip`, `Vero_CYP3A7.zip` | Archives labeled VERO CYP3A7; retained under their original filenames. |
| `VEROCYP3A8.zip` | Archive labeled VERO CYP3A8. |
| `Vero Cyp3A4_Aflatoxin.zip` | Archive labeled VERO CYP3A4 and aflatoxin. |
| `Vero_CYP1A2.zip`, `Vero_CYP1B1.zip`, `Vero_CYP3A5.zip` | Additional CYP-related archives. |

Archive descriptions reflect their filenames; consult the extracted contents for their exact structures, configurations, and data provenance.

## Computational Workflow

The following diagram illustrates the overall computational workflow for protein–ligand interaction analysis, from molecular docking to structural and biological interpretation.

```mermaid
flowchart TD
    A[Protein Structures and Ligand Inputs] --> B[Molecular Docking]
    B --> C[Docked Ligand Conformations]
    C --> D[PyMOL Structural Analysis]
    D --> E[Spatial Measurements]
    D --> F[Binding-Site Residue Analysis]
    D --> G[Docking Score Analysis]
    E --> H[Structural Interpretation]
    F --> H
    G --> H
    H --> I[Comparison with Biological Evidence]
```

The Python scripts implement the post-docking analysis portion of this workflow. They are not standalone docking engines or an end-to-end automated pipeline.

## Software requirements

- [PyMOL](https://pymol.org/) with its Python API available.
- Compatible protein structure and docked ligand files.
- An archive extraction utility for ZIP files.
- If repeating the upstream docking workflow, consult the related publication and the relevant archive documentation for the tools, versions, and settings used.

## Getting started

Clone or download this repository:

```bash
 git clone https://github.com/Bethel204/Protein-Ligand.git
 cd Protein-Ligand
```

The Python files are intended for a PyMOL environment with the corresponding protein and ligand objects already loaded. They contain dataset-specific object names, atom identifiers, state counts, and, in some cases, manually supplied docking scores. They should not be treated as general-purpose scripts that run unchanged on arbitrary complexes. Review the source and confirm compatibility with the intended structural data before use.

## Related peer-reviewed publication

Sangwan, B., Okoro, U., Atteck, I., Jaruga, P., Ekenna, C., & Fasullo, M. (2026). Toxicity and DNA adduct formation reinforce AI-guided prediction of aflatoxin B1 bioactivation in VERO E6 cells. *Toxins, 18*(8), 339. https://doi.org/10.3390/toxins18080339

- [Publisher article](https://www.mdpi.com/2072-6651/18/8/339)
- [PubMed record](https://pubmed.ncbi.nlm.nih.gov/42646768/)

The publication combines computational structural analysis with independent biological evidence of AFB1 bioactivation in VERO-E6 cells. The repository documents related computational resources; it is not represented as a complete reproduction package for every experiment reported in the article.

## Scientific interpretation and limitations

Docking scores are computational estimates, not experimentally measured binding free energies. Structural proximity and residue neighborhoods are geometric observations and do not independently establish catalytic activity, reaction rates, or isoform-specific metabolic contributions. Biological conclusions should be evaluated against independent experimental evidence and the limitations discussed in the related publication.

The scripts use established methods and software; appropriate attribution should be retained when reusing them. Refer to the publication for the full methodological context and references.

## Maintainer

**Ugochukwu Bethel Okoro**  
Computer Science, University at Albany, State University of New York (SUNY)  
[GitHub profile](https://github.com/Bethel204)

## License and reuse

No explicit repository license was visible at the time this documentation was prepared. Public availability does not by itself grant permission to redistribute or modify all materials. Contact the maintainer and observe any applicable third-party data and software licenses before reuse.
