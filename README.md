China Rainy-Season Precipitation Reconstruction Dataset over the Past 500 Years—CRP Dataset Documentation
1. Dataset Overview 
This dataset provides continuous reconstructed rainy-season precipitation series for China from 1470 to 2022, covering 92 stations nationwide. The dataset was developed using high-quality historical drought–flood grade records and modern precipitation observations through station-scale nonlinear time-series models based on long short-term memory (LSTM) networks. Compared with traditional static mapping or linear statistical methods, this dataset substantially improves the temporal consistency, spatial stability, and identification of extreme events in historical precipitation reconstructions. The data are provided in both station-based NetCDF and Excel formats to facilitate use in climate change, hydrology, and extreme-event research.
2. Data Content and File Structure
The dataset contains the following files:
(1) CRP_Dataset_station_data.nc
Format: NetCDF
Structure:
Dimensions: time (1470–2022) and station (92 stations)
Variables:
CRP(time, station): Rainy-season precipitation (mm)
CRP_IQR(time, station): Interquartile range of ensemble predictions (mm)
CRP_P25(time, station): 25th percentile of ensemble predictions (mm)
CRP_P75(time, station): 75th percentile of ensemble predictions (mm)m
lat(station): latitude
lon(station): longitude
Missing values: NaN
Features: Suitable for climate analysis, visualization, spatiotemporal statistics, and model-driven studies.
(2) CRP_Dataset.xlsx
Content: Annual reconstructed rainy-season precipitation data for each station from 1470 to 2022.
Purpose: Facilitates rapid data browsing, data import, and basic analysis.
(3) station.xlsx
Content: Station names, latitude and longitude, climatic regions, and start and end years.
3. Data Sources and Reconstruction Framework
3.1 Historical Drought–Flood Grade Data
The reconstruction uses historical drought–flood grade data for China from 1470 to 2022. The data were derived from the Atlas of Drought and Flood Distribution in China over the Past 500 Years, its supplementary versions, and compilations of historical documents, including local gazetteers, archives, and disaster records. The data have a long temporal span of more than 500 years, broad spatial coverage, high record density, and a consistent classification system based on Grades 1–5. In this study, the original drought–flood grades were uniformly encoded and quality-checked and then transformed from discrete grades into continuous sequences representing wet–dry direction and anomaly magnitude, making them more suitable for temporal model learning.
3.2 Modern Precipitation Observations
Modern precipitation observations used for model calibration and validation were obtained from the China Meteorological Element Station Observation Dataset (1956–2022). GHCN-Mv4 records (1840–1955) were used for independent evaluation of the historical reconstruction.
3.3 Station-Matching Principle
Historical drought–flood stations and modern precipitation stations were matched point by point using the co-located station-matching principle. This study compared co-located station matching with neighborhood-mean matching based on a 30 km buffer. The co-located station approach performed better in both goodness of fit and reconstruction consistency. Therefore, the final dataset was retained at the station scale without gridded interpolation.
4. Data Format and Variable Description
4.1 NetCDF File (CRP_Dataset_station_data.nc)
dimensions:
    time = 553  // 1470–2022
    station = 92
variables:
float CRP(time, station);
    double CRP_IQR(time, station);
    double CRP_P25(time, station);
    double CRP_P75(time, station);;
    float lat(station);
    float lon(station);
global attributes:
title = China Rainy-season Precipitation Reconstruction Dataset (CRP), 1470-2022;
institution = China Institute of Water Resources and Hydropower Research;
source = Historical drought/flood records + modern precipitation observations + LSTM model;
missing_value = NaN;
4.2 Excel File (CRP_Dataset.xlsx)
CRP: Annual rainy-season precipitation at each station (mm)
CRP_IQR: Interquartile range of ensemble predictions (mm)
CRP_P25: 25th percentile of ensemble predictions (mm)
CRP_P75: 75th percentile of ensemble predictions (mm)
All four worksheets use the same ordering of years and stations. Missing values are represented by NaN.
4.3 Station Information (station.xlsx)
The file contains the following variables:
name: station name 
lat / lon: latitude and longitude 
region: climatic region 
start / end: start and end years 
period: classification based on the temporal coverage of historical records
4.4 Auxiliary uncertainty variables and usage notes
For the trained station-specific LSTM models, dropout was enabled during inference to generate 100 stochastic predictions while keeping the model weights and inputs fixed. The following statistics were calculated from the ensemble predictions for each station and year:
CRP_P25 = Q25: The 25th percentile of the 100 predictions, representing the lower bound of the ensemble interquartile interval.
CRP_P75 = Q75: The 75th percentile of the 100 predictions, representing the upper bound of the ensemble interquartile interval.
CRP_IQR = CRP_P75 − CRP_P25: The interquartile range, representing the width of the middle 50% of the ensemble predictions.
All three auxiliary variables are expressed in mm and have dimensions (time, station). They are calculated only for valid historical reconstruction records during 1470–1955. Values are set to NaN for historical years with missing records and for the modern instrumental observation period (1956–2022).
5 Data access and code
All data and code are stored in the GitHub repository:
(http)
The repository contains:
Data preprocessing code
Model construction and validation code
Station-specific model files (model.h5)
6 Recommended citation
Users of this dataset are encouraged to cite the following paper:
Tan, W. L. et al. China Rainy-Season Precipitation Reconstruction Dataset (CRP), 1470–2022. Zenodo. https://doi.org/10.5281/zenodo.24617372 (2026)
