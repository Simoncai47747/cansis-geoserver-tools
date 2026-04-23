##
## **************************************************
## Author:  Simon Cai (s53cai@uwaterloo.ca)
## Purpose: To bulk download map images with custom bounding boxes
##              using WMS (Web Map Service).
## Created: 2025-10-15 --Updated on 2026-04-08
## **************************************************

import os
from owslib.wms import WebMapService

# GeoServer WMS endpoint (update to your organization's public URL)
URL = "https://sis.agr.gc.ca/geoserver/ows/?service=WMS&acceptversions=2.0.1&request=GetCapabilities"
VERSION = "1.1.1"

# Bounding box: (Left, Bottom, Right, Top)
# Example below is the full Canadian extent
BBOX = (-174.50977557451964, 35.716931692456434, -11.307533047096257, 84.01316195212321)

PROJECTION = "EPSG:4326"
OUTPUT_FORMAT = "image/jpeg"
OUTPUT_SIZE = (1600, 900)
MAP_STYLE = "raster"
OUTPUT_DIR = "."

# List of layers to download (add/remove as needed)
LAYERS = [
    'CanSIS:BD_X0_5_cm_100m1980-2000v1',
    'CanSIS:BD_X15_30_cm_100m1980-2000v1',
    'CanSIS:BD_X5_15_cm_100m1980-2000v1',
]


def listLayers(wms):
    '''
    Consumes a WMS connection and prints all available layer names,
        returns the list of names.

    Effects: Prints layer names to Console.

    listLayers: WebMapService -> (listof Str)
    '''
    layers = list(wms.contents)
    for name in layers:
        print(name)
    return layers


def printLayerInfo(wms, layerName):
    '''
    Consumes a WMS connection and a layer name, prints metadata
        for that layer, returns nothing.

    Effects: Prints layer info to Console.

    printLayerInfo: WebMapService Str -> None
    '''
    layer = wms[layerName]
    print(f"Layer Name: {layer.title}")
    print(f"Full Extent: {layer.boundingBoxWGS84}")
    print(f"Available Styles: {layer.styles}")


def downloadMap(wms, layerName, bbox, projection, outputFormat, outputSize,
                mapStyle, outputDir="."):
    '''
    Consumes a WMS connection and download parameters, downloads the
        map image to a local .jpg file, returns nothing.

    Effects: Downloads a file to disk. Prints status to Console.

    downloadMap: WebMapService Str Tuple Str Str Tuple Str Str -> None
    '''
    # String slicing to remove "CanSIS:" prefix since filenames can't contain ":"
    cleanName = layerName.split(":")[-1]
    extension = outputFormat.split("/")[-1].replace("jpeg", "jpg")
    outputFileName = cleanName + "." + extension
    outputPath = os.path.join(outputDir, outputFileName)

    print(f"Downloading {outputFileName}...")

    img = wms.getmap(
        layers=[layerName],
        styles=[mapStyle],
        srs=projection,
        bbox=bbox,
        size=outputSize,
        format=outputFormat,
    )

    with open(outputPath, 'wb') as f:
        f.write(img.read())

    print(f"Successfully Downloaded {outputFileName}")


if __name__ == '__main__':
    wms = WebMapService(URL, version=VERSION)

    # Uncomment to list all available layers:
    # listLayers(wms)

    # Uncomment to print info for a specific layer:
    # printLayerInfo(wms, LAYERS[0])

    # Download all layers in bulk
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    failedLayers = []

    for layer in LAYERS:
        print()
        try:
            downloadMap(wms, layer, BBOX, PROJECTION, OUTPUT_FORMAT,
                        OUTPUT_SIZE, MAP_STYLE, OUTPUT_DIR)
        except Exception as e:
            print(f"Failed to download {layer}: {e}")
            failedLayers.append(layer)

    print()
    if failedLayers:
        print(f"Batch Download Complete with {len(failedLayers)} error(s):")
        for name in failedLayers:
            print(f"  - {name}")
    else:
        print("Batch Download Complete")
