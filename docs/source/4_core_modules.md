# 4. Core Modules & Functionality

IRIS is organized into modular dashboard components, with each widget controlling a specific aspect of spatial visualization, topological analysis, and data management. These components work together to provide an interactive workspace for multiplexed imaging and spatial biology workflows.

## 4.1 Control & Compute Engine

The **Control** module manages global application settings, dataset loading, computational configuration, and real-time analysis metrics.

> **DEMO**: Single TMA sample with channels/markers visualization
![Single-Sample-Channel](_static/Single-Sample-Channel.png)
> **DEMO**: Single TMA sample with segmentation masks overlay (Ch0: Nuclear, Ch1: Cytoplasm)
![Single-Sample-Channel](_static/Single-Sample-Segmentation-Overlay.png)

### Hardware & Processing

* **Hardware Detection:** Automatically detects available CPU resources and optional acceleration backends, including NVIDIA CUDA and Apple Silicon MPS through PyTorch.
* **Processing Mode:** Choose between:
  * **Parallel:** Multi-threaded processing optimized for larger datasets.
  * **Sequential:** Lower-memory processing mode for systems with limited resources.

### Dashboard & Metrics

The Control module features a real-time **Dashboard** that provides real-time statistics for the active dataset:

* **Total Cell Count & Unique Types:** Number of segmented cells and unique cell classes.
* **Functional Tissue Area:** Estimated functional tissue area based on segmented cell coordinates (µm² or px²).
* **Density Proportions:** Cell counts, proportions, and density measurements for each phenotype (cells/µm² or px²).

### Tissue Segmentation & Scaling

* **Auto-Segment Sample Boundary:** Computes a geometric boundary around detected cells to estimate tissue area while excluding empty background regions.
* **Dynamic Scale Bar:** Allows adjustment of physical pixel size (`µm/px`), scale bar size, and placement.

## 4.2 Interactive Legend & Viewer

The **Legend** dynamically tracks all generated spatial layers, bridging Napari's native layer controls with specialized functionality required for highly multiplexed data.

### Layer Management

* **Automated Categorization:** As analyses are run, the legend automatically categorizes new layers into default structural groups: *Channels*, *Phenotypes*, *Cellular Neighborhoods*, and *Interaction Overlays*.
* **Layer Isolation:** Double-click on any layer name in the legend to hide all other elements and view only that specific layer.

### Aesthetics & Customization

* **Color Customization:** Click the color swatch next to any channel or phenotype to open a native hex color picker. This updates the underlying multi-channel colormap in real-time.
* **Custom Channel Grouping:** Right-click any channel to open a context menu, allowing users to move it into a custom sub-group (e.g., grouping "Immune Markers" vs. "Tumor Markers"), simplifying the legend layout when working with large datasets containing 40+ multiplexed channels.

> **DEMO**: Single TMA sample with cell phenotype masks overlay
![Single-Sample-Cell-Phenotype-Overlay](_static/Single-Sample-Cell-Phenotype-Overlay.png)

## 4.3 Multi-Sample Comparison

Designed specifically for cohort-level spatial analysis, the **Comparison** widget handles the simultaneous alignment and comparison of multiple spatial arrays on a single global canvas.

### Automated Grid Alignment

When loading multiple regions of interest (ROIs) or full slides, the engine parses row and column metadata (e.g., `_r1c3_`) directly from sample filenames. It uses this metadata to seamlessly project multiple tissues onto a proportionally spaced 2D grid, ensuring a uniform 50-pixel gap to prevent overlapping arrays.

> **DEMO**: Multiple TMA samples with channels/markers visualization
![Multiple-Sample-Channel](_static/Multiple-Sample-Channel.png)
> **DEMO**: Multiple TMA samples with cell phenotype overlay
![Multiple-Sample-Cell-Phenotype-Overlay](_static/Multiple-Sample-Cell-Phenotype-Overlay.png)

### Global Canvas Synchronization

* **Camera Syncing:** Panning, zooming, and translations are automatically synchronized across all loaded samples on the canvas, allowing for consistent visual comparison across multiple tissues.
* **Anchor Bounding Boxes:** Every sample is wrapped in a yellow `Bounds - [SampleName]` polygon layer. Clicking and dragging this boundary box dynamically translates all associated layers (images, points, masks, and interaction overlays) belonging to that specific sample in unison.
* **Batch Canvas Management:** Selectively add, remove, or clear specific samples from the active memory pool via the checkable list without needing to restart the application or reload master `.csv` documents.

> **DEMO**: Multiple TMA samples with batch processing
![Multiple-Sample-Bounds-Batch](_static/Multiple-Sample-Bounds-Batch.png)

## 4.4 Marker Expression & Histograms

The **Markers** widget is an exploratory data analysis (EDA) tool for dynamically visualizing numeric marker intensities and individual single-cell profiles.

### Data Scaling & Layout

* **Data Scaling Modes:** Using a dropdown, users can toggle between **Raw**, **Arcsinh** (with an adjustable cofactor), **Z-Score**, and **MinMax** scaling to normalize fluorescence distributions.
* **Custom Plot Stacking:** Check specific markers to stack them in the plotting view. Users can click and drag rows in the list to visually reorder the sequence of the rendered histograms.

> **DEMO**: Single TMA sample with quick right-click inspection on marker intensity histogram
![Single-Sample-Marker-Histogram](_static/Single-Sample-Marker-Histogram.png)

### Interactive Single-Cell Querying

* **Spatial to Histogram Raycasting:** Right-click any cell directly on the visual canvas. The viewer identifies the selected cell and links it to its expression profile. This allows users to see exactly where that specific cell's expression profile falls relative to the entire population.
* **Rapid Phenotyping Corrections:** Right-clicking a cell also opens a context menu displaying its current ID and phenotype. Users can use this menu to manually override and re-assign its phenotype class or create a brand new class, which instantaneously updates the canvas layers and the master data tables in memory.

> **DEMO**: Multiple TMA samples with quick right-click inspection on marker intensity histogram
![Multiple-Sample-Quick-Change](_static/Multiple-Sample-Quick-Change.png)
