# STAC Specs

STAC (SpatioTemporal Asset Catalog) specification is an open, community-driven standard that provides a common language to describe, index, and discover geospatial assets (such as satellite imagery, aerial photography, and vector datasets).

CoRE Stack consistently publishes its structured data in the form of STAC Catalogs for Tehsil Level and Pan India Datasets.

STAC items for these datasets tell you what a layer covers, what its fields mean, and link to the data, style, and metadata.

This guide outlines 4 ways to leverage the potential of STAC specs: directly access the STAC Browser to get familiar with the datasets, use PySTAC-Client to access the datasets programmatically, load them directly in GeoLibre, and load them in QGIS.

---

## Browse the catalog in STAC Browser { #option-1-browse-the-catalog-in-stac-browser }

- **STAC dashboard:** [https://stac.core-stack.org/](https://stac.core-stack.org/)
- **Video guide on YouTube:** [https://youtu.be/v6uz0bcCw0A](https://youtu.be/v6uz0bcCw0A)

### 1. Open the Pan India and Tehsil Level branches

Open the dashboard. It contains **Pan India** and **Tehsil Level** catalogs. Pan India layers cover India and are grouped by theme, including administrative and hydrological boundaries. Open an item to read its description, field meanings and units.

<figure>
  <img alt="Figure 1. Pan India collections grouped by theme" src="../../assets/stac-specs/fig-01-pan-india-collections.png" loading="lazy" />
  <figcaption>Figure 1. Pan India collections grouped by theme</figcaption>
</figure>

### 2. Follow the administrative hierarchy

Choose **Tehsil Level &rarr; State &rarr; District &rarr; Tehsil**. The screenshots show the state list and the Angul district and tehsil in Odisha.

<figure>
  <img alt="Figure 2. The Tehsil Level catalog listing states" src="../../assets/stac-specs/fig-02-tehsil-level-states.png" loading="lazy" />
  <figcaption>Figure 2. The Tehsil Level catalog listing states</figcaption>
</figure>

<figure>
  <img alt="Figure 3. A district collection listing its tehsils" src="../../assets/stac-specs/fig-03-district-tehsils.png" loading="lazy" />
  <figcaption>Figure 3. A district collection listing its tehsils</figcaption>
</figure>

Open a tehsil to view its vector and raster items, then choose a layer.

<figure>
  <img alt="Figure 4. Vector and raster items in a tehsil collection" src="../../assets/stac-specs/fig-04-tehsil-items.png" loading="lazy" />
  <figcaption>Figure 4. Vector and raster items in a tehsil collection</figcaption>
</figure>

### 3. Inspect a vector item and download its assets

Open **Annual water balance**. Read the description at the top and **Metadata and Calculations** on the right to understand the fields. In **Assets**, use the data and style links or download buttons to obtain the layer and its QGIS style. These files can be reused in another geospatial platform or in code.

Use **Source** to open the structured item metadata. It contains the item description, coverage and asset links for programmatic access.

<figure>
  <img alt="Figure 5. Annual water balance vector item with metadata and asset links" src="../../assets/stac-specs/fig-05-annual-water-balance-item.png" loading="lazy" />
  <figcaption>Figure 5. Annual water balance vector item with metadata and asset links</figcaption>
</figure>

### 4. Inspect a raster item and download its style

Return to the item list and open **Land Use Land Cover** for the required year. Check the coverage period, description and class meanings. In **Assets**, download the raster data and its style. The QGIS section shows how to apply the downloaded QML style.

<figure>
  <img alt="Figure 6. Land Use Land Cover raster item with class descriptions and assets" src="../../assets/stac-specs/fig-06-lulc-raster-item.png" loading="lazy" />
  <figcaption>Figure 6. Land Use Land Cover raster item with class descriptions and assets</figcaption>
</figure>

---

## Access STAC indexed data programmatically in Python { #option-2-access-stac-indexed-data-programmatically-in-python }

- **STAC API endpoint:** [https://api.stac.core-stack.org/](https://api.stac.core-stack.org/)
- **STAC usage notebook:** [Open 05_use_stac.ipynb in Google Colab](https://colab.research.google.com/drive/1SquKh-jAuu9EHdz0t_2BeY7ki8KCWBkk?usp=sharing)

Open `05_use_stac.ipynb` in Google Colab or a local Jupyter environment. It installs its Python packages, connects to the STAC API with PySTAC-Client, and lists matching items in a readable table. Run the cells in order.

### 1. Choose the collection and area

Run **Set up**, then **Open the API and choose a collection**. The default collection is `masalia`, in Dumka, Jharkhand.

<figure>
  <img alt="Figure 7. Notebook input cells for the STAC API collection" src="../../assets/stac-specs/fig-07-notebook-collection-input.png" loading="lazy" />
  <figcaption>Figure 7. Notebook input cells for the STAC API collection</figcaption>
</figure>

In **Find layers for an area**, edit the bounding box and check the orange rectangle on the basemap.

### 2. Filter the item list and inspect the assets

Use **Search by location** to inspect the item table. Add a date interval or an exact keyword to narrow the search. The filters operate on item metadata through the STAC API; `limit` sets the page size and `max_items` caps the returned items.

A bounding box is written as **west, south, east, north** in longitude and latitude. The notebook example is `[87.077057, 24.086295, 87.300217, 24.288611]`. Use the dataset coverage period when choosing a date range.

!!! note
    Spatial filtering filters the item list by bbox coverage; it does not crop the layers based on bbox extent.

### 3. Read a vector layer or a raster

Select the item ID and review its asset URLs. The **Drainage Lines** vector example requests GeoJSON from WFS with a bounding box and uses the existing `ORDER` field. Its QML supplies the category labels, colours and line widths.

<figure>
  <img alt="Figure 8. Drainage Lines vector example styled with the published QML" src="../../assets/stac-specs/fig-08-drainage-lines-styled.png" loading="lazy" />
  <figcaption>Figure 8. Drainage Lines vector example styled with the published QML</figcaption>
</figure>

The raster example reads the GeoTIFF asset and uses its published land-cover classes. Keep each dataset with its matching QML style. The same data and style assets can be loaded in GeoLibre or QGIS, as described below.

---

## Add a STAC layer in GeoLibre { #option-3-add-a-stac-layer-in-geolibre }

- **GeoLibre web app:** [https://web.geolibre.app/](https://web.geolibre.app/)
- **Video guide on YouTube:** [https://youtu.be/BT6oIsk_L7E](https://youtu.be/BT6oIsk_L7E)

Use the GeoLibre web app or desktop app.

!!! tip
    CoRE Stack data can also be explored through GeoLibre on the CoRE Stack Explore Data page: [https://www.explorer.core-stack.org/explore_data](https://www.explorer.core-stack.org/explore_data).

### 1. Connect to the STAC API

Choose **Add Data &rarr; STAC Layer** to open the **STAC Catalogs** panel on the right. You can also open it through **Plugins &rarr; Web Services &rarr; STAC Catalogs**.

<figure>
  <img alt="Figure 9. Connect to the STAC API in the STAC Catalogs panel" src="../../assets/stac-specs/fig-09-geolibre-stac-connect.png" loading="lazy" />
  <figcaption>Figure 9. Connect to the STAC API in the STAC Catalogs panel</figcaption>
</figure>

Enter the endpoint below in **STAC catalog or API URL** and click **Connect**:

- **STAC API:** [https://api.stac.core-stack.org/](https://api.stac.core-stack.org/)

Select `masalia` from the collections list, then click **Search items** to browse its datasets.

In **Additional search parameters (JSON, STAC API only)**, use an `ids` list to find an exact item, as shown below. Put text in double quotes and item IDs inside square brackets:

```
{"ids": ["jharkhand_dumka_masalia_drainage_lines_vector"]}
```

<figure>
  <img alt="Figure 10. Search Masalia items using ids list shown" src="../../assets/stac-specs/fig-10-geolibre-search-ids.png" loading="lazy" />
  <figcaption>Figure 10. Search Masalia items using ids list shown</figcaption>
</figure>

### 2. Add a vector layer and import its style

Select **Drainage Lines** and use **Zoom** to view its coverage. Choose **Vector Layer &mdash; GeoJSON** in the asset dropdown and click **Add**. Select **QGIS Style file** in the dropdown and click **Download**. If the link opens the QML on GitHub, save the file or copy the complete QML text.

Open **Layer actions** and choose **Styles &rarr; Import style from file** or **Import style from text&hellip;**. Select the saved QML file, or paste the copied QML text, then click **Import**. If the drainage lines are faint, use the **Layer Style** panel to increase **Stroke width**, as shown in the video.

<figure>
  <img alt="Figure 11. Import a vector layer style from the layer action menu" src="../../assets/stac-specs/fig-11-geolibre-import-vector-style.png" loading="lazy" />
  <figcaption>Figure 11. Import a vector layer style from the layer action menu</figcaption>
</figure>

### 3. Find items around the map view

Use **Search places** to find **Dumka, Jharkhand** and focus the map around the area of interest. In the STAC panel, clear the JSON filter and enable **Limit search to the current map extent**. Use **Draw bbox on map** to refine the area, then click **Search items**.

Adjust the box when the map frame includes too much area. Review the results and use **Load more** to see additional items.

<figure>
  <img alt="Figure 12. Draw a bounding box and search for items around the map view" src="../../assets/stac-specs/fig-12-geolibre-draw-bbox.png" loading="lazy" />
  <figcaption>Figure 12. Draw a bounding box and search for items around the map view</figcaption>
</figure>

### 4. Create the raster class style in GeoLibre

Select **CLART**. Choose **Raster Layer &mdash; COG** in the asset dropdown and click **Download**. Open **Add Data &rarr; Raster Layer** and select the downloaded GeoTIFF. Download the item's **QGIS Style** asset. In the raster example, the QML class style is recreated using the raster attribute table. Read the class values, labels and colours from the QML file.

Open the layer action menu and choose **Open Raster attribute table**. For each raster class, enter its label and colour. Use the colour picker's **HEX** input to copy the colour from the QML file. Choose **Apply symbology** to preview the result and repeat for the remaining classes.

<figure>
  <img alt="Figure 13. Edit raster class labels and colours in the attribute table" src="../../assets/stac-specs/fig-13-geolibre-raster-attribute-table.png" loading="lazy" />
  <figcaption>Figure 13. Edit raster class labels and colours in the attribute table</figcaption>
</figure>

After styling all classes, choose **Apply symbology** and **To legend**. Use **CSV** to export the raster attribute table for reuse. Check that the map and legend use the intended labels and colours.

<figure>
  <img alt="Figure 14. Styled raster with class labels and a map legend" src="../../assets/stac-specs/fig-14-geolibre-styled-raster-legend.png" loading="lazy" />
  <figcaption>Figure 14. Styled raster with class labels and a map legend</figcaption>
</figure>

For broader guidance on using GeoLibre through the CoRE Stack KYL page, follow the existing GeoLibre usage guide:

- **GeoLibre usage guide:** [Open the GeoLibre usage guide](https://docs.google.com/document/d/11wW9kKSCGzXQk4WAvPsKXkOMLWVYuZX_BmxS7xLLaQg/edit?usp=sharing)

---

## Use STAC in QGIS { #option-4-use-stac-in-qgis }

- **Video guide on YouTube:** [https://youtu.be/oYiUnxZoXyc](https://youtu.be/oYiUnxZoXyc)

This tutorial uses QGIS 3.44 and its native STAC entry in the **Browser** panel. Start with a new QGIS project, e.g. **CoRE Stack STAC Catalog Usage**.

### 1. Add the STAC API connection

In the **Browser** panel, right-click **STAC &rarr; New STAC Connection**. Enter a name such as **CoRE Stack**, paste the STAC API endpoint into **URL**, and click **OK**.

- **STAC API:** [https://api.stac.core-stack.org/](https://api.stac.core-stack.org/)

<figure>
  <img alt="Figure 15. Create the native STAC API connection in QGIS" src="../../assets/stac-specs/fig-15-qgis-new-stac-connection.png" loading="lazy" />
  <figcaption>Figure 15. Create the native STAC API connection in QGIS</figcaption>
</figure>

Click **Connect** to list the available dataset items. **All Collections** is shown here without a spatial filter. Download only the required item assets for your project.

### 2. Search around Dumka

Add **OpenStreetMap** from **XYZ Tiles** in the Browser panel. Use **Pan Map** and the mouse wheel to navigate to your desired location, say, Dumka in Jharkhand. Open **Filters&hellip;** and scroll the collections list to load more entries.

Enable **Spatial Extent** and choose **Use Current Map Canvas Extent** from its menu.

Under **Only search within specific collections**, select **Dumka**, **Kathikund**, **Masalia** and **Shikaripara**, then click **OK**. The item footprints show the areas covered by the selected collections.

<figure>
  <img alt="Figure 16. Select nearby tehsil collections using the map extent" src="../../assets/stac-specs/fig-16-qgis-filter-collections.png" loading="lazy" />
  <figcaption>Figure 16. Select nearby tehsil collections using the map extent</figcaption>
</figure>

### 3. Narrow the search to Masalia

Return to the map and pan and zoom to Masalia. Open **Filters&hellip;** again, set **Spatial Extent** to the current map canvas extent and keep only `masalia` selected. Click **OK**, then select **Land Use Land Cover: 2024**. Its reporting period is **July 2024 to June 2025**. Use the item's **Details** option to inspect its description, coverage and asset links.

<figure>
  <img alt="Figure 17. Limit the search to the Masalia collection and bounding box" src="../../assets/stac-specs/fig-17-qgis-masalia-search.png" loading="lazy" />
  <figcaption>Figure 17. Limit the search to the Masalia collection and bounding box</figcaption>
</figure>

### 4. Download the raster and its QML style

Right-click the item and choose **Download Assets**. Set the download location to your project's asset folder. Select both the **data** asset and the **style** asset, then click **OK**. Keep the downloaded GeoTIFF and QML file together.

<figure>
  <img alt="Figure 18. Download the data and style assets into the project folder" src="../../assets/stac-specs/fig-18-qgis-download-assets.png" loading="lazy" />
  <figcaption>Figure 18. Download the data and style assets into the project folder</figcaption>
</figure>

Use the data asset for the map layer. The thumbnail is a preview. Vector items commonly link to GeoJSON served by WFS; raster items commonly link to GeoTIFF served by WCS.

### 5. Load the raster and apply its style

Choose **Layer &rarr; Add Layer &rarr; Add Raster Layer**. Browse to the downloaded GeoTIFF, add it to the project and zoom to the layer.

Select the raster and open the **Layer Styling** panel. Choose **Style Manager &rarr; Load Style**, select the downloaded QML file, and open it. Set **Global Opacity** to 100% (or around 80%) if needed. The map and legend should now show the standard aligned land-cover colours and class labels.

<figure>
  <img alt="Figure 19. Load the QML style from the Layer Styling panel" src="../../assets/stac-specs/fig-19-qgis-load-qml-style.png" loading="lazy" />
  <figcaption>Figure 19. Load the QML style from the Layer Styling panel</figcaption>
</figure>

A style changes the layer's presentation, not its underlying data.

### 6. Save the project with its assets

Choose **Project &rarr; Save**. Keep the QGIS project, downloaded raster and QML style in the project folder so that you can reopen the project and continue working with its assets.

<figure>
  <img alt="Figure 20. Save the QGIS project with the styled raster and legend" src="../../assets/stac-specs/fig-20-qgis-save-project.png" loading="lazy" />
  <figcaption>Figure 20. Save the QGIS project with the styled raster and legend</figcaption>
</figure>

---

## How STAC Relates To The Public APIs

Use STAC when you want:

- downloadable files
- styles for QGIS
- collection and item metadata
- schema and field descriptions
- browseable asset catalogs by geography or theme

Use [Public APIs](public-apis.md) when you want:

- precomputed data of some tehsils (`active locations`)

These are complementary:

- STAC gives you asset-centric metadata and downloads
- public APIs give you task-centric and app-centric payloads

For field-level response schemas and descriptions, see [API Metadata](api-metadata.md).

Both connect back to the same computation and publication pipeline.

---

## For People Adding Or Improving Metadata

The backend spec source to keep in mind is:

- `core-stack-backend/computing/STAC_specs`

When adding or improving metadata, make sure the resulting items explain:

- what the dataset is
- which geography and time window it covers
- which asset is the primary data asset
- whether a style file exists

---

## References

- **STAC specification:** [https://stacspec.org/en/](https://stacspec.org/en/)
- **PySTAC-Client documentation:** [https://pystac-client.readthedocs.io/en/stable/usage.html](https://pystac-client.readthedocs.io/en/stable/usage.html)
- **QGIS 3.44 STAC documentation:** [Read the native STAC workflow](https://docs.qgis.org/3.44/en/docs/user_manual/working_with_ogc/ogc_client_support.html#stac-spatiotemporal-asset-catalogs)
- **Companion notebook:** [05_use_stac.ipynb](https://drive.google.com/file/d/1UwJ2XUQgSbUKKNHIoh4HEzloB5why0FJ/view?usp=sharing)
