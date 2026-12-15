# Data Sources and Documentation

This research utilizes two publicly available datasets obtained from the National Oceanic and Atmospheric Administration's (NOAA) Physical Sciences Laboratory (PSL).

## 1. HadISST1.1 Niño 3.4 SST Anomalies

- **Dataset:** Hadley Centre Sea Ice and Sea Surface Temperature (HadISST1.1)
- **Variable:** Niño 3.4 sea surface temperature anomalies
- **Units:** Degrees Celsius (°C)
- **Temporal Resolution:** Monthly
- **Study Period:** January 1980 – December 2025
- **Study Region:** 5°N–5°S, 170°W–120°W
- **Source:** NOAA Physical Sciences Laboratory

### Purpose

This dataset is used to classify monthly observations into El Niño, La Niña, and ENSO-neutral conditions.

### Preprocessing

Prior to analysis, temporal coordinates were standardized into a common datetime format, and missing SST anomaly values, denoted by -99.99, were replaced with NaN to prevent erroneous values from influencing subsequent calculations. A centered three-month running mean was then applied to the SST anomalies to minimize short-term fluctuations and better characterize persistent ENSO conditions. The dataset was subsequently restricted to the designated study period of January 1980 through December 2025, and monthly observations were classified as El Niño, La Niña, or ENSO-neutral.

### Data Access

- NOAA PSL: https://psl.noaa.gov/
- NOAA ENSO Data Resources: https://psl.noaa.gov/enso/data.html

Upon landing on the PSL page, navigate to the three bars at the top right of the page and select "Data" from the drop down, then "All" from that drop down. On this page under "Weather and Climate" choose "Atmospheric/Ocean Monthly Timeseries". Then you can navigate to the Niño 3.4 SST Index from HadISST1.1 and download it in a variety of file types. This analysis uses a CSV.

## 2. NCEP/NCAR Reanalysis 1

- **Dataset:** NCEP/NCAR Reanalysis 1
- **Variable:** Zonal wind (u)
- **Units:** Meters per second (m/s)
- **Pressure Level:** 200 hPa
- **Temporal Resolution:** Monthly
- **Spatial Resolution:** 2.5° × 2.5°
- **Study Period:** January 1980 – December 2025
- **Study Region:** 20°N–60°N, 140°E–120°W
- **Source:** NOAA Physical Sciences Laboratory

### Purpose

This dataset is used to identify the latitude and intensity of the North Pacific jet stream and evaluate its spatial and seasonal variability across ENSO phases.

### Preprocessing

The atmospheric reanalysis dataset was initially inspected to evaluate its dimensions, coordinates, numerical ranges, and missing values. The zonal wind data were then restricted to the 200-hPa pressure level and spatially subset to a geographic domain extending from 20°N to 60°N and 140°E to 120°W to isolate the North Pacific jet stream. The original spatial resolution of 2.5° × 2.5° was maintained, yielding 17 latitudinal and 41 longitudinal grid points. Observations were subsequently restricted to the designated 46-year study period and temporally aligned with the corresponding monthly Niño 3.4 SST anomalies.

### Data Access

- NOAA Physical Sciences Laboratory: https://psl.noaa.gov/

When you land on the PSL page, navigate to the three lines in the top right and select "Data" from the dropdown and then "All" from the sub-dropdown. Then select "Reanalysis Datasets" and the "NCEP/NCAR Reanalysis I". From there, select "The monthly and other derived data currently available on-line." Choose from the "Download and Plot Data" section the "u-wind;Mean;Pressure Levels;Monthly" dataset and choose the graph icon to "Plot/Subset all Files". I chose 200mb and using the entire default range is fine because we can cut it in preprocessing. At the bottom of this page you should select "Download subset of data defined by options".
