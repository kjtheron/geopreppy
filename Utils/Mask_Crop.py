'''
Author: 
Script writin by Kasselman Jurie Theron
Copyright 2023 Kasselman Jurie Theron

Description:
Script will take an image and crop/mask it to a vector extent.
User needs to provide path to image and vector.

Argumemts
input: Full path to the tif file
output: Full path to where the file will be saved
vect: Full path to vector
in_memory: Boolean, whether to save output to disk (false) or in RAM (true)
'''

# Load libraries
import os
from osgeo import gdal
gdal.UseExceptions()

# Create function
def crop_mask_raster(vect="", input="", output="", in_memory=False):
     # Create in memory raster
     if in_memory == True:
          # Create in memory output
          output = os.path.basename(input)
          output = os.path.join('/vsimem/Crop_' + output)

          # Check if input raster is in memory
          if "vsimem" in input:
               input = gdal.Open(input)
          else:
               input = input          

          # GDAL Warp command
          gdal.Warp(output,
                    input,
                    format="GTiff",
                    cutlineDSName=vect,
                    cropToCutline=True)

          # Return
          return f"{output}"
     
     else:
          # Check if input raster is in memory
          if "vsimem" in input:
               input = gdal.Open(input)
          else:
               input = input

          # GDAL Warp command
          gdal.Warp(output,
                    input,
                    format="GTiff",
                    cutlineDSName=vect,
                    cropToCutline=True)

          # Return
          return f"{output}"