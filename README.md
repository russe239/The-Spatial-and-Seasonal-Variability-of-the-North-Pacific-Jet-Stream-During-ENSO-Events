# The Spatial and Seasonal Variability of the North Pacific Jet Stream During ENSO Events

**Author:** Kate M. Russell  

## Project Overview

The El Niño Southern Oscillation (ENSO) is a coupled ocean-atmosphere phenomenon that influences global atmospheric circulation and seasonal weather patterns. This study investigates the spatial and seasonal variability of the North Pacific jet stream during El Niño, La Niña, and ENSO-neutral conditions, with particular emphasis on its latitude and intensity.

## Research Question

How do the latitude and intensity of the North Pacific jet stream vary seasonally between El Niño, La Niña, and ENSO-neutral conditions?

## Introduction

ENSO has been a widely discussed topic this winter given its influence on seasonal weather patterns (Us all right now particularly care about the winter weather). The motivation for this project was to combine these discussions with my curiosity about how ENSO interacts with the North Pacific jet stream, which largely influences surface temperatures and other synoptic processes throughout the U.S. and across the globe. I was particularly interested in exploring this variability because of its implications for aviation. I wondered whether, in certain years, we could see variations in air carrier operating costs, shorter or longer flight times, and other operational impacts. Although the influence on aviation is not directly discussed in this project, future research could explore these relationships!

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

Additional dataset information and download instructions are provided in data/README.md

## Methodology

Two datasets were obtained from NOAA’s Physical Sciences Laboratory, cleaned, and subsetted to the designated study period of January 1980 through December 2025, with the zonal wind data additionally subsetted to the North Pacific study region. Monthly observations were then classified by meteorological season and ENSO phase using a centered three-month running mean of Niño 3.4 SST anomalies and thresholds of ±0.5°C. The latitude and intensity of the North Pacific jet stream were determined by identifying the maximum 200-hPa zonal wind velocity and its corresponding latitude at each longitude before averaging across all longitudes. Seasonal averages, spatial composites, and deviations from ENSO-neutral conditions were subsequently evaluated to identify relationships between ENSO and jet stream variability.

## Repository Structure

```text
The-Spatial-and-Seasonal-Variability-of-the-North-Pacific-Jet-Stream-During-ENSO-Events/
│
├── data/
│   └── README.md
│
├── figures/
│   ├── sst_anomalies.png
│   ├── seasonal_jet_variability.png
│   ├── spatial_wind_composites.png
│   ├── neutral_relative_differences.png
│   └── seasonal_jet_boxplots.png
│
├── notebooks/
│   └── final_analysis.ipynb
│
├── src/
│   └── jet_analysis.py
│
├── tests/
│   └── test_jet_analysis.py
│
├── .gitignore
├── README.md
└── environment.yml
```

### Directory and File Descriptions

- `data/`: Dataset descriptions and download instructions.
- `figures/`: Exported scientific figures generated throughout the analysis.
- `notebooks/`: Final Jupyter notebook containing data preparation, analysis, visualizations, and scientific interpretation.
- `src/`: Python module containing reusable analysis functions.
- `tests/`: Unit tests verifying the accuracy of the reusable functions.
- `.gitignore`: Specifies files and directories excluded from Git version control.
- `README.md`: Project overview, methodology, results, and reproduction instructions.
- `environment.yml`: Python environment and dependencies required to reproduce the analysis.

Raw datasets are not included in the repository due to file size. Instructions for obtaining the datasets and establishing the local `data/raw/` directory are provided in `data/README.md`.

## Reproducing the Analysis

A complete walkthrough and discussion of the data processing, cleaning, analysis, and scientific interpretation is available in `notebooks/final_analysis.ipynb`. To reproduce the analysis, follow the steps below:

1. Clone or download this GitHub repository.
2. Create and activate the Python environment using the provided `environment.yml` file:

   ```bash
   conda env create -f environment.yml
   conda activate enso3.4-jet-stream-analysis
   ```

3. Obtain both datasets by following the download instructions provided in `data/README.md` and place them in the `data/raw/` directory.
4. Verify the functionality of the reusable functions by running the unit tests from the main project directory:

   ```bash
   python -m pytest tests/ -v
   ```

5. Launch JupyterLab and open `notebooks/final_analysis.ipynb`.
6. Restart the kernel and run all cells sequentially from beginning to end.

All data processing, calculations, and scientific figures can be reproduced by following these steps. The generated figures are automatically exported to the `figures/` directory.

## Results

Preliminary results suggest that El Niño and La Niña do not necessarily produce equal and opposite atmospheric responses. Although jet stream latitude generally shifts southward during El Niño and northward during La Niña relative to neutral conditions, jet stream intensity exhibits a more asymmetric relationship.

## Limitations

This analysis utilizes monthly reanalysis data and geographically averaged jet stream characteristics. Consequently, shorter-term atmospheric variability and localized jet stream features may not be fully represented. The analysis is primarily descriptive and does not establish statistical significance or causation.

## References and Resources
- Rayner, N. A., Parker, D. E., Horton, E. B.,
  Folland, C. K., Alexander, L. V., Rowell, D. P.,
  Kent, E. C., & Kaplan, A. (2003). Global analyses
  of sea surface temperature, sea ice, and night
  marine air temperature since the late nineteenth
  century. Journal of Geophysical Research:
  Atmospheres, 108(D14), 4407.
  https://doi.org/10.1029/2002JD002670

- Kalnay, E., et al. (1996). The NCEP/NCAR 40-Year
  Reanalysis Project. Bulletin of the American
  Meteorological Society, 77(3), 437–471.

## AI Disclosure

Generative AI (ChatGPT, OpenAI) was used as a coding/troubleshooting and organizational aid throughout this project. AI assistance was primarily used to help assist, modify, debug, and document Python code for data preprocessing, analysis, visualization, and unit testing. AI was also used to assist with GitHub repository organization, Markdown formatting, and grammatical revisions. Example prompts included “Can you explain what this piece of code is doing?”, “Can you take this rough code and add descriptive "print" labels to it so the output is clear?”, and “Does my repository structure meet the requirements of the assignment?” The development of the research question, selection of datasets, methodological decisions, interpretation of scientific figures, evaluation of the physical reasonableness of the results, and development of scientific conclusions were conducted by myself.
