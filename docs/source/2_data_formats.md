# 2. Data Preparation & Formats

IRIS requires a strict file naming convention and specific tabular formats to correctly bind multi-channel imaging arrays to single-cell phenotypic data.

## Directory Structure

All spatial data for a given project should be organized into a single parent directory. IRIS matches images and masks based on prefix alignment. When adding rxcx (representing row x, column x to auto-align TMA samples when laoding multiple at once). Ensure the images and masks follow this directory structure:

```text
Project_Data_Directory/
├── SampleA_image.tiff       # Example: Whole-slide raw multiplexed image
├── SampleA_mask.tiff        # Example: Whole-slide segmented mask
├── SampleB_r1c1_image.tiff  # Example: TMA multiplexed image
├── SampleB_r1c1_mask.tiff   # Example: TMA segmented mask
└── Master_Cell_Annotations.csv
```

For each sample:

- `SampleA_image.tiff` contains the multiplexed imaging data.
- `SampleA_mask.tiff` contains the corresponding cell segmentation labels.
- `Master_Cell_Annotations.csv` contains the single-cell measurements and phenotype information for either all samples or selected samples of interest.

## Imaging Data Requirements

The visualization engine uses `tifffile` to load high-resolution arrays into memory.

### 1. Multiplexed Images (`*_image.tiff`)

- **Naming Convention:** Files must end exactly with `_image.tiff`. The prefix (e.g., `SampleA_xx`) serves as the unique global identifier for the sample.
- **Format:** Multi-page or multi-dimensional TIFF arrays. The first dimension must represent the channels (e.g., a shape of `[C, Y, X]`).

### 2. Segmentation Masks (`*_mask.tiff`)

- **Naming Convention:** Files must end exactly with `_mask.tiff` and share the exact prefix of their corresponding image.
- **Format:** Integer TIFF arrays (`np.uint32` recommended).
- **Multi-compartment Support:** The engine supports multi-channel masks (e.g., shape `[2, Y, X]`). If provided, `Channel 0` is treated as the primary boundary (e.g., nucleus) and `Channel 1` as the secondary mask (e.g., cytoplasm or whole cell) for distance geometry calculations.

## Single-Cell Annotations

Cellular features and phenotypes must be provided in a tabular format (`.csv` or `.xlsx`). IRIS uses centroid coordinates, sample identifiers, and segmentation labels to associate each row with the corresponding segmented object.

### Required Columns

The master annotation document must contain the following headers (case-sensitive):

- `Image`: Sample identifier matching the TIFF prefix (e.g., `SampleA_r1c1_xx`).
- `Pos_X`: X-coordinate of the cell centroid.
- `Pos_Y`: Y-coordinate of the cell centroid.
- **Phenotype Reference:** Categorical cell type annotations. The dropdown menu will automatically search for `Verified_CellType` or `CellType` by default, though any column can be manually selected in the UI.

### Optional Expression Columns

Any remaining numeric columns (e.g., `CD8_Mean_Intensity`) will be automatically ingested by the **Marker Expression & Histograms** widget for interactive plotting.

## Configuration Sheets

Users can provide optional configuration files to standardize visualization settings across experiments.

### Channel to Marker Mapping

- **Required Headers:** `channels` (integer index, starting at 1) and `markers`.

If the TIFF file does not contain embedded OMERO metadata, users can upload a `.csv` or `.xlsx` file to automatically label the channels.
Required columns:

| Column | Description |
| --- | --- |
| `channels` | Channel index starting at 1 |
| `markers` | Marker name associated with the channel |

Example:

| `channels` | `markers` |
| --- | --- |
| 1 | DAPI |
| 2 | CD3 |
| 3 | CD8 |

---

### Custom Color Mapping (Optional)

Users can assign specific hex codes to markers or cell types. **Channel Colors File** requires headers `markers` and `colors`.

| `markers` | `colors` |
| --- | --- |
| CD8 | #FF0000 |

---

**Phenotype Colors File** requires headers `celltypes` and `colors`.

| `celltypes` | `colors` |
| --- | --- |
| CD8+ T cell | #0d00ff |

---
