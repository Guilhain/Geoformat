
from osgeo import ogr
import geoformat

sql_request = """
SELECT 'POINT', st_asbinary(ST_GeomFromText('POINT EMPTY')), st_astext(ST_GeomFromText('POINT EMPTY'))
UNION ALL
SELECT 'LINESTRING', st_asbinary(ST_GeomFromText('LINESTRING EMPTY')),  st_astext(ST_GeomFromText('LINESTRING EMPTY'))
UNION ALL
SELECT 'POLYGON', st_asbinary(ST_GeomFromText('POLYGON EMPTY')),  st_astext(ST_GeomFromText('POLYGON EMPTY'))
UNION ALL
SELECT 'MULTIPOINT', st_asbinary(ST_GeomFromText('MULTIPOINT EMPTY')),  st_astext(ST_GeomFromText('MULTIPOINT EMPTY'))
UNION ALL
SELECT 'MULTILINESTRING', st_asbinary(ST_GeomFromText('MULTILINESTRING EMPTY')),  st_astext(ST_GeomFromText('MULTILINESTRING EMPTY'))
UNION ALL
SELECT 'MULTIPOLYGON', st_asbinary(ST_GeomFromText('MULTIPOLYGON EMPTY')),  st_astext(ST_GeomFromText('MULTIPOLYGON EMPTY'))
UNION ALL
SELECT 'GEOMETRYCOLLECTION', st_asbinary(ST_GeomFromText('GEOMETRYCOLLECTION EMPTY')),  st_astext(ST_GeomFromText('GEOMETRYCOLLECTION EMPTY'))
"""

pg_adress = "PG: host=data-prod-map-001.mappy.priv dbname=world user=redpig password=Flostib4 port=5432"

geolayer = geoformat.sql_select_to_geolayer(pg_adress, sql_request)

for line in geoformat.print_features_data_table(geolayer):
    print(line)

for i_feat, feature in geolayer['features'].items():
    bytes_geom = bytes(bytearray.fromhex(feature['attributes']['st_asbinary']))
    ogr_geom = ogr.CreateGeometryFromWkb(bytes_geom)
    # ogr_geojson_geom = ogr_geom.ExportToJson()
    wkb_geom = ogr_geom.ExportToWkb()
    print(feature['attributes']['?column?'], bytes_geom, ogr_geom, wkb_geom)  # , ogr_geojson_geom)

