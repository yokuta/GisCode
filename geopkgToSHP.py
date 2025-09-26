import glob
import geopandas as gpd
import pandas as pd
import os

folder = r"C:\Users\khora\Downloads\downloads\downloads"
os.chdir(folder)
gpkg_files = glob.glob("*.gpkg")
layer_name = "recinto"
target_crs = "EPSG:25830"

gdfs = []
for path in gpkg_files:
    try:
        gdf = gpd.read_file(path, layer=layer_name)
        gdf = gdf.to_crs(target_crs)
        gdfs.append(gdf)
        print(f"Loaded recinto from {path}")
    except Exception as e:
        print(f"Could not read recinto from {path}: {e}")

merged = pd.concat(gdfs, ignore_index=True)
merged = merged.rename(columns=lambda c: c[:10])
out_path = os.path.join(folder, "recintos_merged.shp")
merged.to_file(out_path, driver="ESRI Shapefile")

print(f"✅ Done → {out_path}")
