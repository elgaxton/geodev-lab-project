import rasterio
import numpy as np

with rasterio.open("data/raw/dem.tif") as src:
    elevation = src.read(1)
    print("Array shape:", elevation.shape)
    print("Smallest value:", elevation.min())
    print("Largest values:", elevation.max())
    
    elevation = src.read(1, masked = True)
    print("Smallest real values:", round(float(elevation.min()), 1))
    print("Largest:", round(float(elevation.max()), 1))
    print("Mean:", round(float(elevation.mean()), 1))
    print("Nodata cells:", round(float(elevation.mask.sum()), 1))
    