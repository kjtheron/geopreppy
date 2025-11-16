'''
Author:
Script writin by Kasselman Jurie Theron
Copyright 2023 Kasselman Jurie Theron

Description:
Script will take an image and reproject it to a new CRS and resolution.
User needs to specify CRS and pixel size in meters.

Argumemts
input: Full path to the tif file
output: Full path to where the file will be saved
res: Pixel size of the output image
crs: Target crs to be used
in_memory: Boolean, whether to save output to disk (false) or in RAM (true)
resampling: method for pixel interpolation "NearestNeighbour" or "Bilinear"
'''

# Load libraries
import os
from osgeo import gdal
gdal.UseExceptions()

# Create function
def project_raster(input="", output="", res=None, crs=None, in_memory=False, resampling = "near"):
     # Create in memory raster
     if in_memory == True:
          # Create in memory name
          output = os.path.basename(input)
          output = os.path.join('/vsimem/Projected_' + output)

          # Check if input raster is in memory
          if "vsimem" in input:
               input = gdal.Open(input)
          else:
               input = input

          # Create crs
          crs = 'EPSG:' + str(crs)

          # Check resampling
          if resampling == "Bilinear":
               # Gdal command
               gdal.Warp(destNameOrDestDS=output,
                         srcDSOrSrcDSTab=input,
                         dstSRS=crs,                         
                         xRes=res,
                         yRes=res,
                         resampleAlg="bilinear")
          else:
               # Gdal command
               gdal.Warp(destNameOrDestDS=output,
                         srcDSOrSrcDSTab=input,
                         dstSRS=crs,
                         resampleAlg="near",
                         xRes=res,
                         yRes=res)
          
          # Return
          return f"{output}"
     
     else:
          # Check if input raster is in memory
          if "vsimem" in input:
               input = gdal.Open(input)
          else:
               input = input          
          
          # Create crs
          crs = 'EPSG:' + str(crs)

          # Check resampling
          if resampling == "Bilinear":
               # Gdal command
               gdal.Warp(destNameOrDestDS=output,
                         srcDSOrSrcDSTab=input,
                         dstSRS=crs,                         
                         xRes=res,
                         yRes=res,
                         resampleAlg="bilinear")
          else:
               # Gdal command
               gdal.Warp(destNameOrDestDS=output,
                         srcDSOrSrcDSTab=input,
                         dstSRS=crs,
                         resampleAlg="near",
                         xRes=res,
                         yRes=res)

          # Return
          return f"{output}"