'''
Author:
Script writin by Kasselman Jurie Theron
Copyright 2023 Kasselman Jurie Theron

Description:
Script will take an image and reproject it to a template image.
The output image withh have the CRS, resolution and origin of 
the template image.

Argumemts
input: Full path to the tif file
target: Full path to the target tif file
output: Full path to where the file will be saved
in_memory: Boolean, whether to save output to disk (false) or in RAM (true)
'''

# Load libraries
import os
from osgeo import gdal
gdal.UseExceptions()

# Create function
def align_raster(input="", target="", output="", in_memory=False):
     # Create in memory raster
     if in_memory == True:
          # Create in memory name
          output = os.path.basename(input)
          output = os.path.join('/vsimem/Align_' + output)
          
          # Check if input raster is in memory
          if "vsimem" in input:
               input = gdal.Open(input)
          else:
               input = input

          # ID crs and resolution of target raster
          target = gdal.Open(target)
          _, xres, _, _, _, yres  = target.GetGeoTransform()
          prj = target.GetProjection()

          # Gdal command
          gdal.Warp(output,
                    input,
                    dstSRS=prj,
                    targetAlignedPixels=True,
                    xRes=xres,
                    yRes=yres)
          
          # Return
          return f"{output}"
     
     else:
          # Check if input raster is in memory
          if "vsimem" in input:
               input = gdal.Open(input)
          else:
               input = input

          # ID crs and resolution of target
          target = gdal.Open(target)
          _, xres, _, _, _, yres  = target.GetGeoTransform()
          prj = target.GetProjection()

          # Gdal command
          gdal.Warp(output,
                    input,
                    dstSRS=prj,
                    targetAlignedPixels=True,
                    xRes=xres,
                    yRes=yres)

          # Return
          return f"{output}"