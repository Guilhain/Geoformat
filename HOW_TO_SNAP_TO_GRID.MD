# Here we want to develop a `st_snaptogrid`-like function.

## Context

This is generally useful for deleting decimal points and rounding geometry coordinates. This function is linked to existing functions and other tools in these branches:
- buffer branch
- draw_geometry branch
- format_coordinate function
- spatial echo library and tile creation

## Buffer Branch

In the buffer branch, the aim was to explain why it is not really clever to use a buffer in your geoprocessing tasks, though it is beneficial for data representation.
> However, for that purpose, it can be very useful to have a geometry visualization, hence the creation of the `draw_geometry` branch.

## Draw Geometry Branch

The draw geometry branch develops classes and methods for geometry visualization. It works fine for basic representations, but we would like to add styles similar to Mapbox/MapLibre styles. There can be a problem with `width` calculation for point-type visualizations.
> It may be very useful to convert coordinates into graph coordinates with resolution (e.g., 4096 for a 512px tile).

## Format Coordinates Function

The `format_coordinates` function is the geoformat function that takes coordinates as input and formats them properly. There is a `delete_duplicate_following_coordinates` parameter in this function that deletes duplicate consecutive coordinates. This can be very useful when you want to simplify coordinates and you have repetition of the same coordinates due to simplification.

## Spatial Echo Tool

This tool allows for operations between WGS 84 (EPSG:4326) coordinates and Web Mercator (EPSG:3857) and local tile coordinates. Each tile has a resolution of 4096, and all geometry in a tile must be simplified to match this resolution. The functions `coordinates_local_to_3857` and `coordinates_3857_to_local` allow for coordinate conversion from one reference system to another (tile-oriented, but it can be adapted).

## Order to Merge and Synchronization between Branches and Tools

The `draw_geometry` branch has integrated some changes into the geoformat library:
- The `format_coordinates` function has a new `translate` parameter.
- A new function, `force_rhr_polygon_coordinates`, has been created for polygon representation.

Based on this summary, we can conclude the following:
- The `draw_geometry` branch must be completed first, with a lite version (without Mapbox/MapLibre integration).
- This will enable basic representations:
  - Priority 1: To check the validity of Spatial Echo coordinates rounding.
  - Priority 2: To illustrate the buffer article.
  - Priority 3: To have a visual and develop `snap_to_grid`.

Once all these tasks are completed, we can add Mapbox and MapLibre style implementations in the draw geometry branch.
