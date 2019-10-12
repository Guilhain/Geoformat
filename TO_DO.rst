Coding doctrine
================

Geocontainer / Geolayer options
--------------------------------

Options doctrine

Default values :

    field_name_filter=None,
    bbox_extent=True,
    bbox_filter=None,
    feature_serialize=False,
    feature_limit=None,
    feature_offset=None,
    clean_data=False

options list with concerned objects and keys

| option name       | obj concern        | attribute | geometry  |
| ----------------- | ------------------ | --------- | --------- |
| layer_id          | geolayer           | no matter | no matter |
| field_name_filter | geolayer / feature | True      | False     |
| bbox_extent       | geolayer / feature | False     | True      |
| bbox_filter       | feature            | False     | True      |
| feature_serialize | feature            | both      | both      |
| feature_limit     | feature            | no matter | no matter |
| feature_offset    | geolayer           | no matter | no matter |
| clean_data        | geolayer/feature   | True      | False     |


GEOMETRIES
----------
When it is possible force geometries coordinates data like input is an MULTI GEOMETRY

variables
---------

KEY format
----------
a format key is always test in lower case and resitute in lowercase
a geometry name must be agnostic. it is always tested in uppercase and is restitute in human readable string :

- 'Point',
- 'LineString',
- 'Polygon',
- 'MultiPoint',
- 'MultiLineString',
- 'MultiPolygon',
- 'GeometryCollection'


Active Branch
=============

add_geojson_lib
---------------

- Add new homemade driver to read Geojson file
- Add new homemade driver to write Geojson file
- Redefine concept of Geolayer and Geocontainer and how options are articulated AND write a documentation
- create generic function to create geometry on feature
- create generic function to create attribute on feature
- create generic function to create geolayer
- create generic function to create geocontainer
- compare with ogr function


Convex Hull
-----------

sources : https://en.wikibooks.org/wiki/Algorithm_Implementation/Geometry/Convex_hull/Monotone_chain


Idea(s)
========
- with Python 3.6 all dictonnary are ordered then "index" key in fields metadata is no need to be supported ?
- create a geolayer with a list of features
- review this feature clause_where_combination
- add function in MAP_1635_2049 inside script.py
- create new geolayer skeleton inspire from existing geolayer
- add ogr layer in ogr_layer_to geolayer
- add ogr data source object in ogr_layers_to_geolayer

Old Branch
==========

Clause(s)
---------

- Harmonise output
- use index (if exists)
- add multiple value (cobminatio)in order_by [CANCEL]
- add multiple combination in where [CANCEL]



