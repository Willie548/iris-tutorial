# 6. Exports & Outputs

IRIS provides structured exports of spatial measurements, neighborhood assignments, and statistical analyses in tidy data formats suitable for downstream analysis.

These outputs are designed to integrate with common single-cell and spatial analysis workflows in R (e.g., Seurat, Giotto) and Python (e.g., Scanpy, Squidpy).

All exported files preserve sample identifiers and cell-level mappings to support reproducible downstream analyses.

## 6.1 Batch Sample Statistics

- **Location:** `Control Widget` -> `Export Batch Statistics`
- **File Format:** `.csv` (`batch_sample_statistics.csv`)

This export provides a sample-level summary for all datasets currently loaded in IRIS. It is useful for cohort-level quality control, sample comparison, and exploratory analysis.

**Included Metrics:**

- Total Tissue Area (µm² or px²)
- Total Cellular Density
- Absolute counts for every identified phenotype
- Relative percentage proportions (%) of each phenotype
- Localized spatial densities (cells/µm²) for each phenotype

## 6.2 Cellular Neighborhood Profiles

- **Location:** `Neighborhood Widget` -> `Export Profiles CSV`
- **File Formats:** `.csv`

Extracting cellular neighborhoods yields two highly valuable data tables for downstream analysis:

1. **Niche Composition Matrix (`cellular_neighborhood_profiles.csv`):** A cross-tabulated matrix showing the exact proportion of every cell type within each distinct Niche ID (e.g., proving Niche 1 is 80% Macrophages and 20% Tumor cells).

    | Niche ID | Tumor | Macrophage | T Cell |
    | --- | ---: | ---: | ---: |
    | 1 | 0.20 | 0.70 | 0.10 |
    | 2 | 0.80 | 0.05 | 0.15 |

2. **Single-Cell Assignments (`*_cell_assignments.csv`):** This is often the most critical output for single-cell and spatial downstream analysis workflows. The engine appends a new column, `Cellular_Neighborhood`, to the master single-cell annotation dataset with the new niche.

## 6.3 Pairwise Spatial Proximity

- **Location:** `Interaction Widget` -> `Export Matrices CSV`
- **File Format:** `.csv` (`pairwise_proximity_metrics.csv`)

Instead of exporting a difficult-to-parse 3D correlation matrix (Sample × Source × Target), the engine "unrolls" the spatial interaction data into a long-form, tidy layout.

**Included Columns:**

- `Sample_ID`
- `Source_Phenotype` (The central anchor cell)
- `Target_Phenotype` (The neighboring query cell)
- `Observed_Interactions` (Raw count of physical touches/proximities)
- `Expected_Interactions` (Count established by Monte Carlo null-hypothesis)
- `Enrichment_Ratio` (Observed / Expected)
- `Z_Score` (Statistical magnitude of attraction/avoidance)
- `P_Value` (Significance derived from the permutation testing)

## 6.4 Global Interaction Profiles (Cohort-Level)

- **Location:** `Interaction Widget` -> `Export Global Cohort Metrics`
- **File Format:** `.xlsx` (`Global_Interaction_Profiles.xlsx`)

For large cohorts, IRIS can aggregate spatial interaction results across multiple samples into a consolidated Excel workbook. This export summarizes cohort-level spatial interaction signatures across all loaded samples.

## Statistical Aggregation

IRIS combines sample-level interaction statistics using **Stouffer's Z-score method**, a meta-analysis approach for combining independent Z-score estimates. The resulting workbook provides:

- Aggregate Z-scores
- Combined significance estimates
- Cohort-level phenotype interaction profiles

These summaries allow users to evaluate consistent spatial relationships across an entire study cohort.
