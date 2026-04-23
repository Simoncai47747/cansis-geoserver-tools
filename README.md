# Cansis Geoserver Tools

Python scripts for bulk downloading geospatial data from GeoServer using OGC Web Coverage Service (WCS) and Web Map Service (WMS), plus a user guide for connecting to these services in QGIS and ArcGIS Pro.

Built during a co-op placement at Agriculture and Agri-Food Canada (AAFC) to support the CanSIS (Canadian Soil Information Service) team's access to a newly set up GeoServer instance.

## What's Included

**`wcs_download.py`** Downloads raster coverages (GeoTIFFs) via WCS with configurable bounding boxes. Supports single and bulk downloads.

**`wms_download.py`** Downloads rendered map images (JPEGs) via WMS with configurable bounding boxes and output sizes. Supports single and bulk downloads.

**`docs/ogc_services_user_guide.md`** — Step-by-step guide for connecting to WCS/WMS in QGIS, ArcGIS Pro, and Python.

## Project Structure

```
cansis-geoserver-tools/
├── wcs_download.py                     # Bulk WCS raster downloader
├── wms_download.py                     # Bulk WMS map image downloader
└── docs/
    └── ogc_services_user_guide.md      # QGIS, ArcGIS Pro, and Python guide
```

## Usage

### Requirements

```
pip install owslib
```

### WCS — Download Raster Coverages

Edit the config section in `wcs_download.py` to set your GeoServer URL, coverages, and bounding box:

```python
URL = "http://your-geoserver.org/geoserver/ows?service=WCS&acceptversions=2.0.1&request=GetCapabilities"

COVERAGES = [
    'CanSIS__BD_X0_5_cm_100m1980-2000_epsg4326',
    'CanSIS__BD_X15_30_cm_100m1980-2000_epsg4326',
]

BBOX = [
    ('Long', -95.153668, -74.319519),  # Ontario extent
    ('Lat', 41.676556, 56.859365),
]
OUTPUT_DIR = "."  # Directory to save downloaded files
```

```
python wcs_download.py
```

### WMS — Download Map Images

Edit the config section in `wms_download.py` to set your GeoServer URL, layers, and bounding box:

```python
URL = "https://your-geoserver.org/geoserver/ows?service=WMS&version=1.1.1&request=GetCapabilities"

LAYERS = [
    'CanSIS:BD_X0_5_cm_100m1980-2000_epsg4326',
    'CanSIS:BD_X15_30_cm_100m1980-2000_epsg4326',
]

BBOX = (-95.153668, 41.676556, -74.319519, 56.859365)  # Ontario
OUTPUT_DIR = "."  # Directory to save downloaded files
```

```
python wms_download.py
```

### Utility Functions

Both scripts include helper functions you can use interactively:

```python
from wcs_download import listCoverages, printCoverageInfo
from owslib.wcs import WebCoverageService

wcs = WebCoverageService(URL, version="2.0.1")
listCoverages(wcs)           # Print all available coverages
printCoverageInfo(wcs, "CanSIS__BD_X0_5_cm_100m1980-2000_epsg4326")
```

## WCS vs WMS

| | WCS | WMS |
|---|---|---|
| **Returns** | Raw raster data (GeoTIFF) | Rendered map image (JPEG/PNG) |
| **Use for** | Analysis, further processing | Visualization, quick previews |
| **File type** | .tiff | .jpg / .png |

## Note

> **The GeoServer URLs in the scripts currently point to internal AAFC endpoints.** You can replace them with your GeoServer URL to use it for your needs.

## Tech Stack

Python, OWSLib, WCS 2.0.1, WMS 1.1.1

## OGC Web services user guide

[You can also see the PDF version of the User Manual hosted by CanSIS](https://sis.agr.gc.ca/cansis/publications/guides/User_Guide_OGC_Services.pdf)

## License

[MIT](./LICENSE)
