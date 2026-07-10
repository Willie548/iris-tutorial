# Interactive Research viewer for Integrated Spatiomics (IRIS)

**IRIS (Interactive Research viewer for Integrated Spatiomics)** is a Python-based visual analytics environment for exploring highly multiplexed immunofluorescence (mIF) and spatial single-cell imaging datasets.

Developed by the **Enfield Lab at BC Cancer Research Institute**, IRIS connects multiplexed imaging data with spatial computational analysis through an interactive graphical interface. The platform enables researchers to visualize tissue architecture, identify cellular neighborhoods, quantify phenotype interactions, and perform spatial analyses without requiring custom programming.

## Key Features

- **Multi-Sample Visualization:** Project and compare multiple regions of interest (ROIs) on a unified spatial canvas with automated sample alignment.
- **Spatial Analytics Engine:** Compute cellular neighborhoods, phenotype enrichment, and spatial interaction metrics using optimized spatial algorithms.
- **Interactive Single-Cell Exploration:** Select individual cells directly from the tissue view and inspect their marker expression profiles relative to the population.
- **Structured Data Exports:** Export neighborhood assignments, interaction statistics, and sample summaries in tidy `.csv` and `.xlsx` formats compatible with downstream analysis workflows in R and Python.

## Highlights

::::{tab-set}
:::{tab-item} Multi-Sample Grid
![Multi-Sample Comparison Grid](_static/gallery_multisample.png)
*Automated alignment and synchronized camera control for cohort-level tissue comparisons.*
:::
:::{tab-item} Spatial Neighborhoods
![Cellular Neighborhood Extraction](_static/gallery_neighborhoods.png)
*Real-time extraction of K-Means and Leiden-based spatial niches overlaid on physical tissue.*
:::
:::{tab-item} Interactive Heatmaps
![Pairwise Interactions](_static/gallery_interactions.png)
*Monte Carlo simulated spatial proximity matrices denoting non-random cellular attractions.*
:::
::::

## Documentation

```{toctree}
:maxdepth: 2
:caption: User Guide

1_installation
2_data_formats
3_quick_start
4_core_modules
5_spatial_analysis
6_exports_outputs
