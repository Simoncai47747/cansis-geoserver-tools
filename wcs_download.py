##
## **************************************************
## Author:  Simon Cai (s53cai@uwaterloo.ca)
## Purpose: To bulk download raster coverages with custom bounding boxes
##              using WCS (Web Coverage Service).
## Created: 2025-10-15 --Updated on 2026-04-08
## **************************************************

import os
from owslib.wcs import WebCoverageService

# GeoServer WCS endpoint (update to your organization's public URL)
URL = "https://sis.agr.gc.ca/geoserver/ows/?service=WCS&acceptversions=2.0.1&request=GetCapabilities"
VERSION = "2.0.1"

# Bounding box as WCS 2.0 subsets: (axis, min, max)
# Example below is Ontario
BBOX = [
    ('Long', -95.153668, -74.319519),
    ('Lat', 41.676556, 56.859365),
]

PROJECTION = "EPSG:4326"
OUTPUT_FORMAT = "image/tiff"
OUTPUT_DIR = "."

# List of coverages to download (add/remove as needed)
COVERAGES = [
    'CanSIS__BD_X0_5_cm_100m1980-2000v1',
    'CanSIS__BD_X15_30_cm_100m1980-2000v1',
    'CanSIS__BD_X5_15_cm_100m1980-2000v1',
]


def listCoverages(wcs):
    '''
    Consumes a WCS connection and prints all available coverage names,
        returns the list of names.

    Effects: Prints coverage names to Console.

    listCoverages: WebCoverageService -> (listof Str)
    '''
    coverages = list(wcs.contents.keys())
    for name in coverages:
        print(name)
    return coverages


def printCoverageInfo(wcs, layerName):
    '''
    Consumes a WCS connection and a layer name, prints metadata
        for that coverage, returns nothing.

    Effects: Prints layer info to Console.

    printCoverageInfo: WebCoverageService Str -> None
    '''
    layer = wcs[layerName]
    print(f"Layer Name: {layer.id}")
    print(f"Full Extent: {layer.boundingBoxWGS84}")
    print(f"Available Formats: {layer.supportedFormats}")


def downloadCoverage(wcs, layerName, bbox, projection, outputFormat,
                     outputDir="."):
    '''
    Consumes a WCS connection and download parameters, downloads the
        coverage to a local .tiff file, returns nothing.

    Effects: Downloads a file to disk. Prints status to Console.

    downloadCoverage: WebCoverageService Str (listof Tuple) Str Str Str -> None
    '''
    outputFileName = layerName + ".tiff"
    outputPath = os.path.join(outputDir, outputFileName)

    print(f"Downloading {outputFileName}...")

    mapData = wcs.getCoverage(
        identifier=[layerName],
        format=outputFormat,
        crs=projection,
        subsets=bbox
    )

    with open(outputPath, 'wb') as f:
        f.write(mapData.read())

    print(f"Successfully Downloaded {outputFileName}")


if __name__ == '__main__':
    wcs = WebCoverageService(URL, version=VERSION)

    # Uncomment to list all available coverages:
    # listCoverages(wcs)

    # Uncomment to print info for a specific coverage:
    # printCoverageInfo(wcs, COVERAGES[0])

    # Download all coverages in bulk
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    failedCoverages = []

    for coverage in COVERAGES:
        print()
        try:
            downloadCoverage(wcs, coverage, BBOX, PROJECTION, OUTPUT_FORMAT,
                             OUTPUT_DIR)
        except Exception as e:
            print(f"Failed to download {coverage}: {e}")
            failedCoverages.append(coverage)

    print()
    if failedCoverages:
        print(f"Batch Download Complete with {len(failedCoverages)} error(s):")
        for name in failedCoverages:
            print(f"  - {name}")
    else:
        print("Batch Download Complete")
