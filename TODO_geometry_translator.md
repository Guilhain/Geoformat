
- add creating bbox option for geoformat geometry (DONE !)
- bbox is list or tuple (DONE) ?
    - Bbox is a tuple because their are deduced from the geographical coordinates
- add OGR Geometry conversion (DONE !)

- what we do for EMPTY geometries ?
    no coordinates no bbox (cf below)

    | i_feat | ?column?           | st_asbinary                                | st_astext                | st_asgeojson                                  |
    |--------|--------------------|--------------------------------------------|--------------------------|-----------------------------------------------|
    | 0      | POINT              | 0101000000000000000000F87F000000000000F87F | POINT EMPTY              | {"type":"Point","coordinates":[]}             |
    | 1      | LINESTRING         | 010200000000000000                         | LINESTRING EMPTY         | {"type":"LineString","coordinates":[]}        |
    | 2      | POLYGON            | 010300000000000000                         | POLYGON EMPTY            | {"type":"Polygon","coordinates":[]}           |
    | 3      | MULTIPOINT         | 010400000000000000                         | MULTIPOINT EMPTY         | {"type":"MultiPoint","coordinates":[]}        |
    | 4      | MULTILINESTRING    | 010500000000000000                         | MULTILINESTRING EMPTY    | {"type":"MultiLineString","coordinates":[]}   |
    | 5      | MULTIPOLYGON       | 010600000000000000                         | MULTIPOLYGON EMPTY       | {"type":"MultiPolygon","coordinates":[]}      |
    | 6      | GEOMETRYCOLLECTION | 010700000000000000                         | GEOMETRYCOLLECTION EMPTY | {"type":"GeometryCollection","geometries":[]} |

    wkt_to_geometry DONE
    geometry_to_wkt DONE
    wkb_to_geometry DONE (must be tested specially geometry collection with empty geom)
    geometry_to_wkb DONE


- perf test multi change of geometry geojson/wkt/wkb