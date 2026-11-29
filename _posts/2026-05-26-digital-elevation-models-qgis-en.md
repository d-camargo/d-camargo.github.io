---
layout: post
title: "Digital Elevation Model (DEM): what it is and how to use it in QGIS"
description: "What a Digital Elevation Model (DEM) is, how DSM and DTM differ, where to download SRTM data and how to build slope maps in QGIS."
lang: en
ref: modelos-digitais-de-elevacao-qgis
category: "Geoprocessing"
permalink: /en/2026/05/26/digital-elevation-models-qgis.html
image: /assets/images/dem_cover.png
---

The **Digital Elevation Model (DEM)** is the continuous digital representation of the elevations of the Earth's surface. In civil engineering, environmental engineering and urban planning, it serves as the fundamental dataset for topographic analysis and spatial modeling.

![3D representation of a Digital Elevation Model](/assets/images/dem_cover.png)

Structured as a grid (*raster*), each cell or pixel of a DEM stores a specific elevation value relative to sea level. From this matrix, a series of products essential to infrastructure projects can be derived.

In this article, we explain the differences between surface and terrain models, present the main global data sources and show how to download and process these files for free using QGIS.

## DSM x DTM: What is the difference?

In engineering and geoprocessing, the DEM is split into two essential variations:

*   **Digital Surface Model (DSM):** Represents the ground elevation plus all the natural and artificial features above it, such as tree canopies, forests and buildings. It is a picture of everything that sits "on top".
*   **Digital Terrain Model (DTM):** Represents strictly the topography of the bare ground, with all objects and structures above the surface digitally removed.

![Illustration showing the difference between the Digital Surface Model and the Digital Terrain Model](/assets/images/dsm_dtm_concept.png)

In engineering practice, DTMs are the basis for topographic calculations. They allow you to extract slope maps, model water flow patterns, view the terrain in 3D, analyze watersheds and estimate cut and fill volumes in infrastructure works.

### How can LiDAR "remove" vegetation to create the DTM?

The trick behind the DTM often comes from **LiDAR** (*Light Detection and Ranging*) technology. LiDAR can remove vegetation digitally because a single laser pulse can generate multiple returns.

When the sensor emits light over a forest, part of the laser beam hits leaves and branches and returns immediately (first returns). However, some of that light passes through gaps in the vegetation and reaches the bare ground below (last return). The system records all these returns within fractions of a second, creating a highly detailed 3D point cloud. Software then filters this cloud, separating trees and buildings from the ground. Once the vegetation is discarded, only the real topography of the terrain (the DTM) remains.

## Where to find elevation data?

The main data sources combine satellite missions with broad coverage and recent laser scanning technologies for high precision.

**Free Global Sources (More Traditional):**
*   **SRTM (*Shuttle Radar Topography Mission*):** Surveyed in 2000 by radar interferometry (using two antennas aboard a space shuttle). It is the most popular dataset in the world, offering free elevation models at 30 m and 90 m resolution.
*   **ASTER GDEM and ALOS (AW3D30):** Use optical sensors to capture pairs of stereo images (images of the same place from different angles) to calculate elevation. They offer free data at 30 m resolution.

**High-Precision Sources (More Recent):**
*   **LiDAR and Drones:** The survey is carried out by airplanes, helicopters or drones. Recent radar satellites, such as TanDEM-X, also provide very high resolution (about 12 meters) on a global scale. Locally, drones with high-resolution cameras or lightweight LiDAR sensors are increasingly used to build accurate models of construction sites. You can find free LiDAR data and DTMs on platforms such as **OpenTopography**.

## Tutorial: Downloading and Preparing Data in QGIS

To work with this data in practice, QGIS is a good choice: it is free, open source and reads the most common DEM formats.

### 1. How to download SRTM data from OpenTopography in QGIS

The most practical way to get free data is through plugins:
1. **Installing the Plugin:** Go to *Plugins > Manage and Install Plugins*. Search for "OpenTopography DEM Downloader" and install it.
2. **Creating the API Key:** Create a free account on the [OpenTopography](https://portal.opentopography.org) portal. In the *API Key* section, request your key and copy the code.
3. **Selecting the Area:** In QGIS, zoom the map to your area of interest.
4. **Download:** Open the plugin, select the DEM type (such as SRTM), set the extent by clicking "Use Map Canvas Extent", paste your API key and click *Run*. (Maximum area limit: 4,050,000 km².)

### 2. Clipping and Reprojecting Your DEM

Before analyzing, it is essential to prepare the spatial data:
*   **Reproject (Warp):** Go to *Raster > Projections > Warp (Reproject)*. Select the DEM, choose the target coordinate reference system (CRS), such as SIRGAS 2000 UTM, and enter "-9999" in the "NoData value" field. Run it.
*   **Clip:** With a polygon of your study area, go to *Raster > Extraction > Clip Raster by Mask Layer*. Select the reprojected DEM and the mask layer, then run it.

## Generating and Using Slope Maps

With the DEM ready, we can extract the slope map, which shows the inclination of the terrain (the angle between the surface and a horizontal plane). It is usually expressed in degrees (0° to 90°) or as a percentage.

**How to generate it in QGIS:**
Go to *Raster > Analysis > Slope*. Select your DEM as the input file, choose where to save the output and run it.

**Practical Applications in Engineering:**
*   **Stability analysis:** Identify steep slopes at risk of landslides.
*   **Hydrological modeling:** Predict flow patterns and map flood zones.
*   **Land-use planning:** Locate flat areas suitable for construction, reducing earthmoving costs.

### Classifying Slopes with the Raster Calculator

To make the map easier to read, we usually group the angles into thematic "classes". In the **Raster Calculator** (*Raster > Raster Calculator*), we use logical tests.

For example, to classify slopes of up to 10° (Class 1 - Suitable) and greater than 10° (Class 2 - Unsuitable), the formula would be:
`("Slope@1" <= 10) * 1 + ("Slope@1" > 10) * 2`

### Identifying Risk Areas

The slope map reaches its full potential when combined with other environmental information layers (land use, geology, rainfall indices):
*   **Landslide Risk:** Areas with steep slopes + unstable soils + lack of vegetation.
*   **Flood Risk:** Areas with very low slope (floodplains) + proximity to rivers.

The result is a **risk zoning map**, vital for avoiding construction in dangerous locations and planning containment measures.

---
**References:**
*   Ramdani, Fatwa. *Exploring the Earth with QGIS: A Guide to Using Satellite Imagery at Its Full Potential* (Springer, 2023).
*   Garg, P.K. *Remote Sensing. Theory and Applications* (Mercury Learning and Information, 2024).
