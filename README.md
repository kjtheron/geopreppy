## About
Some basic python and gdal functions to process geospatial data

## Set up
Download and install `conda`. Open terminal and run:
```bash
conda create --name geopreppy
conda activate geopreppy
conda install -c conda-forge numpy gdal rioxarray matplotlib tqdm
```

## How to use
```bash
python -m Utils.Project "C:\Users\Jurie\Desktop\TEST\carbon.tif" "C:\Users\Jurie\Desktop\TEST\Projected_carbon.tif" --res 300 --crs 32198
```
