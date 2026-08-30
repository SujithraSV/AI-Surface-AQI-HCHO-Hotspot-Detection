# Methodology
Real 155-band stack is median-coarsened to 12x12; inputs are NO2, HCHO, AAI, temperature and wind speed. 7-day ConvLSTM sequences and chronological splits are used. Only coordinate-verified station targets receive loss weight. HCHO hotspot is 90th percentile; RF excludes HCHO as a predictor.
