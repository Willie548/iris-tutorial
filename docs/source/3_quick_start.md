# 3. Quick Start

This section provides a streamlined workflow to initialize IRIS: load a sample, and begin visualizing multiplexed data.

## Step 1: Launch the Application

Activate the virtual environment and run the main entry point:

```bash
python main.py
```

The viewer will open with the custom dock widgets positioned on the right panel.

## Step 2: Load the Image Directory

1. Navigate to the Control widget on the right-hand panel.
2. Click `Load Image Directory` and select the folder containing `*_image.tiff` and `*_mask.tiff` files.
3. If images lack embedded channel metadata, a dialog will prompt the user to provide a `Channel-to-Marker mapping sheet` (as detailed in the Data Preparation section).

![Channel-to-Marker mapping](_static/Channel-to-Marker-Mapping.png)

## Step 3: Load Cell Annotations

1. In the Control widget, click `Load Cell Type Annotation`.
2. Select the master `.csv` or `.xlsx` file.
3. The `Cell Phenotype dropdown` will automatically populate. Ensure it points to the categorical phenotype column (e.g., `Verified_CellType`).

## Step 4: Visualize Samples on the Canvas

1. Navigate to the `Comparison` widget.
2. Check the box next to a specific sample (or check **Select All**).
3. Click `Add Selected Samples` to Canvas.
4. IRIS will:

   - Map cell coordinates to segmentation masks,
   - Construct spatial KD-Trees,
   - Generate image, mask, and phenotype layers,
   - Display the selected samples in the viewer.

*Tip: Adjust the **Physical Scale (µm/px)** in the Control widget **AFTER** loading samples to ensure accurate spatial geometry and density calculations.*
