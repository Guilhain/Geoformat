Coding doctrine
================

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

TODO in master
----------------

clean typo in functions :
    - segment_intersects_segment
    - segment_intersects_bbox



Convex Hull
--------------

sources : https://en.wikibooks.org/wiki/Algorithm_Implementation/Geometry/Convex_hull/Monotone_chain


Idea(s)
========
- clause(s) -> i_feat list transform to set (most compatible with combinations and intersections)
- create a geolayer with a list of features
- review this feature clause_where_combination
- add function in MAP_1635_2049 inside script.py
- create new geolayer skeleton inspire from existing geolayer
- add ogr layer in ogr_layer_to geolayer
- add ogr data source object in ogr_layers_to_geolayer

Old Branch
==========

Clause(s)
-------

- Harmonise output
- use index (if exists)
- add multiple value (cobminatio)in order_by [CANCEL]
- add multiple combination in where [CANCEL]



