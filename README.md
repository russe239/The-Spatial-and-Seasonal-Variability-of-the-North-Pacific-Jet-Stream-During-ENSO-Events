# The Spatial and Seasonal Variability of the North Pacific Jet Stream During ENSO Events

**Author:** Kate M. Russell  

## Project Overview

The El Niño Southern Oscillation (ENSO) is a coupled ocean-atmosphere phenomenon that influences global atmospheric circulation and seasonal weather patterns. This study investigates the spatial and seasonal variability of the North Pacific jet stream during El Niño, La Niña, and ENSO-neutral conditions, with particular emphasis on its latitude and intensity.

## Research Question

How do the latitude and intensity of the North Pacific jet stream vary seasonally between El Niño, La Niña, and ENSO-neutral conditions?

## Introduction

## Data Sources

Both datasets were obtained from the National Oceanic and Atmospheric Administration's (NOAA) Physical Sciences Laboratory (PSL).

| Dataset | Variable | Units |
| --- | --- | --- |
| HadISST1.1 | Niño 3.4 SST anomalies | °C |
| NCEP/NCAR Reanalysis 1 | 200-hPa zonal wind | m/s |

- **Study Period:** January 1980 – December 2025
- **Temporal Resolution:** Monthly
- **Study Region:** 20°N–60°N, 140°E–120°W
- **Total Monthly Observations:** 552 before filtering

Additional dataset information and download instructions will be provided in the `data/` directory.

## Methodology

1. Import and inspect both datasets
2. Clean missing values and standardize temporal coordinates
3. Calculate a centered three-month running mean of Niño 3.4 SST anomalies
4. Spatially and temporally subset the atmospheric reanalysis data
5. Align the datasets by monthly observation
6. Classify observations by ENSO phase and meteorological season
7. Calculate monthly jet stream latitude and intensity
8. Compare seasonal jet stream characteristics across ENSO phases
9. Evaluate deviations from ENSO-neutral conditions
10. Generate scientific figures and interpret the results

## Repository Structure

## Reproducing the Analysis

## Results

Preliminary results suggest that El Niño and La Niña do not necessarily produce equal and opposite atmospheric responses. Although jet stream latitude generally shifts southward during El Niño and northward during La Niña relative to neutral conditions, jet stream intensity exhibits a more asymmetric relationship.

## Limitations

This analysis utilizes monthly reanalysis data and geographically averaged jet stream characteristics. Consequently, shorter-term atmospheric variability and localized jet stream features may not be fully represented. The analysis is primarily descriptive and does not establish statistical significance or causation.

## References and Resources
