# 5. Spatial Analytics Engine

IRIS is built to handle hundreds of thousands of cells per tissue section. It utilizes highly optimized graph-based networks to compute local cellular compositions and complex multi-cellular spatial relationships.

## 5.1 Cellular Neighborhoods (CNs)

A cellular neighborhood (CN) represents a local microenvironment defined by the phenotypic composition of nearby cells. The **Neighborhood** widget allows users to extract and map localized spatial niches (microenvironments) across the tissue based on the phenotypic composition of a cell's immediate neighbors.

### Algorithm Selection

IRIS supports two approaches for defining cellular neighborhoods:

#### **K-Means (Composition/Centroid-Based):** K-Means identifies groups of cells with similar local phenotypic compositions

1. For each cell, IRIS calculates the phenotype composition of its local neighborhood.
2. Each cell is represented by a composition vector.
3. K-Means clusters these vectors into a user-defined number of neighborhood classes.

#### **Leiden (Graph-Based):** Leiden identifies communities within a spatial cell graph

1. Cells are represented as nodes in a spatial graph.
2. Neighbor relationships define graph edges.
3. Leiden detects communities based on graph connectivity.

### Configuring the Neighborhood Parameters

* **K-Neighbors:** Define the size of the local spatial window. This integer determines how many nearest neighbors are evaluated around each focal cell to construct its composition vector. (Default is often 10-20 for mIF data).
* **Niche Parameters:** * If using *K-Means*, set the target number of unique niches (e.g., 5).
  * If using *Leiden*, set the topological **Resolution** parameter (higher resolution yields more granular, smaller niches).

### Execution and Visualization

Click **Extract Spatial Neighborhoods** to run the pipeline.

1. The engine calculates the composition profiles and assigns a neighborhood ID to every cell.
2. A stacked bar chart is dynamically generated in the widget, showing the exact phenotypic breakdown of each niche.
3. The neighborhoods are projected onto the canvas as a translucent, colored morphological mask layer, allowing users to visually verify the structural regions (e.g., identifying a distinct "Macrophage-enriched tumor core" niche).

> **DEMO**: Single TMA sample with CN function visualization (5 K-Nearest Neighbors, KMeans Clustering, 5 Targerted Clusters)
![Singe-Sample-CN-KMeans](_static/Singe-Sample-CN-KMeans.png)

## 5.2 Pairwise Interactions & Enrichment

The **Interaction** module quantifies the non-random spatial co-occurrence (attraction) or avoidance (repulsion) of specific cell phenotypes across the tissue architecture.

### Spatial Distance Mapping Modes

IRIS supports multiple approaches for defining cellular proximity:

#### **Centroid Radius (KD-Tree):**

A computationally efficient approach based on the physical distance between cell centroids.

#### **Cytoplasm Mask (Morphological Expansion):**

When compartment masks are available, IRIS can calculate distances using segmentation boundaries rather than centroid locations. This provides a more biologically representative measurement for irregularly shaped cells or densely packed tissues.

### Statistical Permutations

To evaluate whether observed interactions differ from random spatial organization, IRIS performs **Monte Carlo simulations** testing.

1. Define the number of permutations (e.g., 1,000).
2. Preserve the original tissue geometry.
3. Randomly shuffle phenotype labels across cells.
4. Recalculate interaction frequencies.
5. Compare observed interactions against the randomized distribution.

> **DEMO**: Single TMA sample with pairwise interaction visualization (Mask-based 10 micron distance)
![Singe-Sample-Interactions-Mask-10](_static/Singe-Sample-Interactions-Mask-10.png)

### Interactive Heatmap Outputs

The results are plotted on an interactive heatmap.

* **Metric Toggle:** Users can switch the heatmap visualization between **Enrichment Ratios** (Observed frequency / Expected frequency) and **Z-Scores** (the statistical magnitude of the attraction/avoidance).
* **Significance Markers:** Asterisks (*) are automatically overlaid on the heatmap squares to denote interactions with P-values < 0.05 based on the permutation tests.
* **Tooltip Data:** Hovering over any square on the heatmap will display a tooltip containing the exact Source Phenotype, Target Phenotype, Z-Score, P-Value, and Raw Count.
