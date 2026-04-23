# User Guide for OGC Services (WCS/WMS)

This guide covers how to connect to and download data from a GeoServer instance using WCS and WMS in QGIS, ArcGIS Pro, and Python.

## Adding Services in QGIS

### Connect to WMS in QGIS

1. Navigate to the **Browser** panel
2. Right-click on **WMS** and click **New Connection**
3. Give your WMS a name under the **Name** prompt
4. Go to your GeoServer web interface
5. Under the **WMS** section, select a version of WMS
6. Copy the link to the XML data
7. In the **URL** prompt, paste the link you just copied
8. Press **OK**

### Add Content via WMS in QGIS

1. Navigate to the **Browser** panel
2. Click and expand the **WMS** section
3. Expand the WMS you just connected to and double-click a layer

### Connect to WCS in QGIS

1. Navigate to the **Browser** panel
2. Right-click on **WCS** and click **New Connection**
3. Give your WCS a name under the **Name** prompt
4. Go to your GeoServer web interface
5. Under the **WCS** section, select a version of WCS
6. Copy the link to the XML data
7. In the **URL** prompt, paste the link you just copied
8. Press **OK**

### Add Content via WCS in QGIS

1. Navigate to the **Browser** panel
2. Click and expand the **WCS** section
3. Expand the WCS you just connected to and double-click a layer

### Export Data via WCS in QGIS

1. Navigate to the **Browser** panel
2. Click and expand the **WCS** section
3. Right-click a raster layer, hover over **Export Layer** and click **To File...**
4. Select the output mode, format, extent, and any other settings
5. Optionally use a shapefile to clip a smaller extent, or use **Map Canvas Extent** to export your current viewport

## Adding Services in ArcGIS Pro

### Connect to WMS in ArcGIS Pro

1. Navigate to **Insert** > **Connections** > **Server**
2. Click **New WMS Server**
3. Go to your GeoServer web interface
4. Under the **WMS** section, select a version of WMS
5. Copy the link to the XML data
6. In the **Server URL** prompt, paste the link you just copied
7. Press **OK**

### Add Content via WMS in ArcGIS Pro

1. Navigate to **Catalog** panel > **Servers**
2. Locate the server you just connected to, right-click a layer and click **Add To Current Project** or **Add to New**

### Connect to WCS in ArcGIS Pro

1. Navigate to **Insert** > **Connections** > **Server**
2. Click **New WCS Server**
3. Go to your GeoServer web interface
4. Under the **WCS** section, select a version of WCS
5. Copy the link to the XML data
6. In the **Server URL** prompt, paste the link you just copied
7. Press **OK**

### Add Content via WCS in ArcGIS Pro

> **Note:** During testing, ArcGIS Pro 3.x encountered compatibility errors when adding content via WCS 2.0.1 from GeoServer. This is a known interoperability issue between these platforms. WMS connections work as expected. The steps below are the expected workflow.

1. Navigate to **Catalog** panel > **Servers**
2. Locate the server you just connected to, right-click a layer and click **Add To Current Project** or **Add to New**

### Export Data via WCS in ArcGIS Pro

1. In the **Contents** panel, navigate to **Data** > **Export Raster**
2. Select your output location, format, and any other configs
3. To export a smaller extent, go to **Clipping Geometry** and select **Current Display Extent** for your viewport, **As Specified Below** for a specific extent, or **Same As Layer** to match another layer's extent

## Services with Python

See `wcs_download.py` and `wms_download.py` for ready-to-use scripts. Both support single and bulk downloads with configurable bounding boxes.

### Quick Start

```
pip install owslib
python wcs_download.py    # Download raster coverages via WCS
python wms_download.py    # Download map images via WMS
```

## Resources

- [GeoServer WCS Documentation](https://docs.geoserver.org/latest/en/user/services/wcs/index.html)
- [ArcGIS WCS Documentation](https://pro.arcgis.com/en/pro-app/latest/help/data/services/use-wcs-services.htm)
- [ArcGIS WMS Documentation](https://pro.arcgis.com/en/pro-app/latest/help/data/services/add-wms-services.htm)
- [QGIS WCS Documentation](https://docs.qgis.org/3.40/en/docs/server_manual/services/wcs.html)
- [QGIS WMS Documentation](https://docs.qgis.org/3.40/en/docs/training_manual/online_resources/wms.html)
