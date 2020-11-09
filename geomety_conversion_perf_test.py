from osgeo import ogr
from shapely.wkt import dumps as wkt_dumps, loads as wkt_loads
from shapely.wkb import dumps as wkb_dumps, loads as wkb_loads
from shapely.geometry import mapping, shape
import time

from geoformat_lib.conversion.geometry_conversion import (
    coordinates_to_bbox,
    bbox_union,
    wkt_to_geometry,
    geometry_to_wkt,
    wkb_to_geometry,
    geometry_to_wkb
)


from tests.data.geometries import (
    POINT,
    POINT_EMPTY,
    MULTIPOINT,
    MULTIPOINT_EMPTY,
    LINESTRING,
    LINESTRING_EMPTY,
    MULTILINESTRING,
    MULTILINESTRING_EMPTY,
    POLYGON,
    POLYGON_EMPTY,
    MULTIPOLYGON,
    MULTIPOLYGON_EMPTY,
    GEOMETRYCOLLECTION,
    GEOMETRYCOLLECTION_EMPTY,
    GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES,
    POINT_WITH_BBOX,
    MULTIPOINT_WITH_BBOX,
    LINESTRING_WITH_BBOX,
    MULTILINESTRING_WITH_BBOX,
    POLYGON_WITH_BBOX,
    MULTIPOLYGON_WITH_BBOX,
    GEOMETRYCOLLECTION_WITH_BBOX,
    GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WITH_BBOX,
    POINT_WKB_BIG_ENDIAN,
    LINESTRING_WKB_BIG_ENDIAN,
    POLYGON_WKB_BIG_ENDIAN,
    MULTIPOINT_WKB_BIG_ENDIAN,
    MULTILINESTRING_WKB_BIG_ENDIAN,
    MULTIPOLYGON_WKB_BIG_ENDIAN,
    GEOMETRYCOLLECTION_WKB_BIG_ENDIAN,
    POINT_WKB_LITTLE_ENDIAN,
    LINESTRING_WKB_LITTLE_ENDIAN,
    POLYGON_WKB_LITTLE_ENDIAN,
    MULTIPOINT_WKB_LITTLE_ENDIAN,
    MULTILINESTRING_WKB_LITTLE_ENDIAN,
    MULTIPOLYGON_WKB_LITTLE_ENDIAN,
    GEOMETRYCOLLECTION_WKB_LITTLE_ENDIAN,
    MULTIPOINT_WKB_VARYING_ENDIAN,
    MULTILINESTRING_WKB_VARYING_ENDIAN,
    MULTIPOLYGON_WKB_VARYING_ENDIAN,
    GEOMETRYCOLLECTION_WKB_VARYING_ENDIAN,
    POINT_EMPTY_WKB_BIG_ENDIAN,
    POINT_EMPTY_WKB_LITTLE_ENDIAN,
    LINESTRING_EMPTY_WKB_BIG_ENDIAN,
    LINESTRING_EMPTY_WKB_LITTLE_ENDIAN,
    POLYGON_EMPTY_WKB_BIG_ENDIAN,
    POLYGON_EMPTY_WKB_LITTLE_ENDIAN,
    MULTIPOINT_EMPTY_WKB_BIG_ENDIAN,
    MULTIPOINT_EMPTY_WKB_LITTLE_ENDIAN,
    MULTILINESTRING_EMPTY_WKB_BIG_ENDIAN,
    MULTILINESTRING_EMPTY_WKB_LITTLE_ENDIAN,
    MULTIPOLYGON_EMPTY_WKB_BIG_ENDIAN,
    MULTIPOLYGON_EMPTY_WKB_LITTLE_ENDIAN,
    GEOMETRYCOLLECTION_EMPTY_WKB_BIG_ENDIAN,
    GEOMETRYCOLLECTION_EMPTY_WKB_LITTLE_ENDIAN,
    GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKB_BIG_ENDIAN,
    GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKB_LITTLE_ENDIAN,
    POINT_WKT,
    POINT_EMPTY_WKT,
    LINESTRING_WKT,
    LINESTRING_EMPTY_WKT,
    POLYGON_WKT,
    POLYGON_EMPTY_WKT,
    MULTIPOINT_WKT,
    MULTIPOINT_EMPTY_WKT,
    MULTILINESTRING_WKT,
    MULTILINESTRING_EMPTY_WKT,
    MULTIPOLYGON_WKT,
    MULTIPOLYGON_EMPTY_WKT,
    GEOMETRYCOLLECTION_WKT,
    GEOMETRYCOLLECTION_EMPTY_WKT,
    GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKT
)
geojson_list = [
    POINT,
    # POINT_EMPTY,
    LINESTRING,
    # LINESTRING_EMPTY,
    POLYGON,
    # POLYGON_EMPTY,
    MULTIPOINT,
    # MULTIPOINT_EMPTY,
    MULTILINESTRING,
    # MULTILINESTRING_EMPTY,
    MULTIPOLYGON,
    # MULTIPOLYGON_EMPTY,
    GEOMETRYCOLLECTION,
    # GEOMETRYCOLLECTION_EMPTY,
    # GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES
]

geoformat_list = [
    POINT_WITH_BBOX,
    # POINT_EMPTY,
    LINESTRING_WITH_BBOX,
    # LINESTRING_EMPTY,
    POLYGON_WITH_BBOX,
    # POLYGON_EMPTY,
    MULTIPOINT_WITH_BBOX,
    # MULTIPOINT_EMPTY,
    MULTILINESTRING_WITH_BBOX,
    # MULTILINESTRING_EMPTY,
    MULTIPOLYGON_WITH_BBOX,
    # MULTIPOLYGON_EMPTY,
    GEOMETRYCOLLECTION_WITH_BBOX,
    # GEOMETRYCOLLECTION_EMPTY,
    # GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WITH_BBOX
]


wkt_list = [
    POINT_WKT,
    # POINT_EMPTY_WKT,
    LINESTRING_WKT,
    # LINESTRING_EMPTY_WKT,
    POLYGON_WKT,
    # POLYGON_EMPTY_WKT,
    MULTIPOINT_WKT,
    # MULTIPOINT_EMPTY_WKT,
    MULTILINESTRING_WKT,
    # MULTILINESTRING_EMPTY_WKT,
    MULTIPOLYGON_WKT,
    # MULTIPOLYGON_EMPTY_WKT,
    GEOMETRYCOLLECTION_WKT,
    # GEOMETRYCOLLECTION_EMPTY_WKT,
    # GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKT
]

wkb_list = [
    POINT_WKB_BIG_ENDIAN,
    # POINT_EMPTY_WKB_BIG_ENDIAN,
    LINESTRING_WKB_BIG_ENDIAN,
    # LINESTRING_EMPTY_WKB_BIG_ENDIAN,
    POLYGON_WKB_BIG_ENDIAN,
    # POLYGON_EMPTY_WKB_BIG_ENDIAN,
    MULTIPOINT_WKB_BIG_ENDIAN,
    # MULTIPOINT_EMPTY_WKB_BIG_ENDIAN,
    MULTILINESTRING_WKB_BIG_ENDIAN,
    # MULTILINESTRING_EMPTY_WKB_BIG_ENDIAN,
    MULTIPOLYGON_WKB_BIG_ENDIAN,
    # MULTIPOLYGON_EMPTY_WKB_BIG_ENDIAN,
    GEOMETRYCOLLECTION_WKB_BIG_ENDIAN,
    # GEOMETRYCOLLECTION_EMPTY_WKB_BIG_ENDIAN,
    # GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKB_BIG_ENDIAN
]


wkb_list_little_endian = [
    POINT_WKB_LITTLE_ENDIAN,
    # POINT_EMPTY_WKB_LITTLE_ENDIAN,
    LINESTRING_WKB_LITTLE_ENDIAN,
    # LINESTRING_EMPTY_WKB_LITTLE_ENDIAN,
    POLYGON_WKB_LITTLE_ENDIAN,
    # POLYGON_EMPTY_WKB_LITTLE_ENDIAN,
    MULTIPOINT_WKB_LITTLE_ENDIAN,
    # MULTIPOINT_EMPTY_WKB_LITTLE_ENDIAN,
    MULTILINESTRING_WKB_LITTLE_ENDIAN,
    # MULTILINESTRING_EMPTY_WKB_LITTLE_ENDIAN,
    MULTIPOLYGON_WKB_LITTLE_ENDIAN,
    # MULTIPOLYGON_EMPTY_WKB_LITTLE_ENDIAN,
    GEOMETRYCOLLECTION_WKB_LITTLE_ENDIAN,
    # GEOMETRYCOLLECTION_EMPTY_WKB_LITTLE_ENDIAN,
    # GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKB_LITTLE_ENDIAN
]



ogr_list = [
    ogr.CreateGeometryFromWkt(POINT_WKT),
    # ogr.CreateGeometryFromWkt(POINT_EMPTY_WKT),
    ogr.CreateGeometryFromWkt(LINESTRING_WKT),
    # ogr.CreateGeometryFromWkt(LINESTRING_EMPTY_WKT),
    ogr.CreateGeometryFromWkt(POLYGON_WKT),
    # ogr.CreateGeometryFromWkt(POLYGON_EMPTY_WKT),
    ogr.CreateGeometryFromWkt(MULTIPOINT_WKT),
    # ogr.CreateGeometryFromWkt(MULTIPOINT_EMPTY_WKT),
    ogr.CreateGeometryFromWkt(MULTILINESTRING_WKT),
    # ogr.CreateGeometryFromWkt(MULTILINESTRING_EMPTY_WKT),
    ogr.CreateGeometryFromWkt(MULTIPOLYGON_WKT),
    # ogr.CreateGeometryFromWkt(MULTIPOLYGON_EMPTY_WKT),
    ogr.CreateGeometryFromWkt(GEOMETRYCOLLECTION_WKT),
    # ogr.CreateGeometryFromWkt(GEOMETRYCOLLECTION_EMPTY_WKT),
    # ogr.CreateGeometryFromWkt(GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKT)
]

shapely_list = [
    wkt_loads(POINT_WKT),
    # wkt_loads(POINT_EMPTY_WKT),
    wkt_loads(LINESTRING_WKT),
    # wkt_loads(LINESTRING_EMPTY_WKT),
    wkt_loads(POLYGON_WKT),
    # wkt_loads(POLYGON_EMPTY_WKT),
    wkt_loads(MULTIPOINT_WKT),
    # wkt_loads(MULTIPOINT_EMPTY_WKT),
    wkt_loads(MULTILINESTRING_WKT),
    # wkt_loads(MULTILINESTRING_EMPTY_WKT),
    wkt_loads(MULTIPOLYGON_WKT),
    # wkt_loads(MULTIPOLYGON_EMPTY_WKT),
    wkt_loads(GEOMETRYCOLLECTION_WKT),
    # wkt_loads(GEOMETRYCOLLECTION_EMPTY_WKT),
    # wkt_loads(GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES_WKT)
]

upper_case_to_geometry_type = {
    'POINT': 'Point',
    'LINESTRING': 'LineString',
    'POLYGON': 'Polygon',
    'MULTIPOINT': 'MultiPoint',
    'MULTILINESTRING': 'MultiLineString',
    'MULTIPOLYGON': 'MultiPolygon',
    'GEOMETRYCOLLECTION': 'GeometryCollection'
}


# verify ogr geometry [OK]
# verify shapely geometry [OK]


# # verify ogr geometry [OK]
# # for i_geometry, ogr_geometry in enumerate(ogr_list):
# #     if ogr_geometry.ExportToWkt() != wkt_list[i_geometry]:
# #         print('wkt error')
# #     if ogr_geometry.ExportToWkb() != wkb_list[i_geometry]:
# #         print('wkb error', geoformat_list[i_geometry], ogr_geometry.ExportToWkb(), wkb_list[i_geometry])
# #     if eval(ogr_geometry.ExportToJson()) != geojson_list[i_geometry]:
# #         print('json error', geoformat_list[i_geometry], eval(ogr_geometry.ExportToJson()), geojson_list[i_geometry])
#
# # verify shapely geometry [OK]
# for i_geometry, shapely_geometry in enumerate(shapely_list):
#     # if wkt_dumps(shapely_geometry) != wkt_list[i_geometry]:
#     #     print('wkt error', wkt_dumps(shapely_geometry), wkt_list[i_geometry], geoformat_list[i_geometry])
#     # if wkb_dumps(shapely_geometry) != wkb_list_little_endian[i_geometry]:
#     #     print(shapely_geometry)
#     #     try:
#     #         print(wkb_dumps(shapely_geometry))
#     #         print(wkb_to_geometry(wkb_dumps(shapely_geometry)))
#     #     except:
#     #         pass
#     #     print('wkb error', wkb_dumps(shapely_geometry), wkb_list_little_endian[i_geometry], geoformat_list[i_geometry])
#     #     print()
#     # geojson_tuple = geojson_list[i_geometry]
#     # if mapping(shapely_geometry) != geojson_list[i_geometry]:
#     #     print('json error', mapping(shapely_geometry), geojson_list[i_geometry], geoformat_list[i_geometry])



def geojson_to_geometry(geojson_geometry):

    output_geometry = {}

    if geojson_geometry['type'] == 'GeometryCollection':
        bbox_collection = ()
        output_geometry['type'] = geojson_geometry['type']
        if geojson_geometry['geometries']:
            geometries_list = [None] * len(geojson_geometry['geometries'])
            for i_geometry, geometry_in_collection in enumerate(geojson_geometry['geometries']):
                new_geometry = geojson_to_geometry(geometry_in_collection)
                if 'bbox' in new_geometry:
                    new_geometry_bbox = new_geometry['bbox']
                    if new_geometry_bbox:
                        if bbox_collection:
                            bbox_collection = bbox_union(new_geometry_bbox, bbox_collection)
                        else:
                            bbox_collection = new_geometry_bbox

                geometries_list[i_geometry] = new_geometry

            output_geometry['geometries'] = geometries_list
        else:
            output_geometry['geometries'] =[]
    else:
        output_geometry['type'] = geojson_geometry['type']
        output_geometry['coordinates'] = geojson_geometry['coordinates']
        if geojson_geometry['coordinates']:
            bbox_geometry = coordinates_to_bbox(geojson_geometry['coordinates'])
            output_geometry['bbox'] = bbox_geometry

    return output_geometry


def geometry_to_geojson(geometry):
    geojson_geometry = {}
    geometry_type_upper = geometry['type'].upper()
    geojson_geometry["type"] = upper_case_to_geometry_type[geometry_type_upper]

    if geometry_type_upper == 'GEOMETRYCOLLECTION':
        if geometry['geometries']:
            geometries_list = [None] * len(geometry["geometries"])
            for i_geom, geometry_in_collection in enumerate(geometry["geometries"]):
                geometries_list[i_geom] = geometry_to_geojson(geometry_in_collection)
            geojson_geometry["geometries"] = geometries_list
        else:
            geojson_geometry['geometries'] = []
    else:
        geojson_geometry['coordinates'] = geometry['coordinates']

    return geojson_geometry


# geoformat vs other format
def geojson_to_geometry_loop(_geojson_list):

    for geojson in _geojson_list:
        geojson
        # geojson_to_geometry(geojson)


def geometry_to_geojson_loop(_geoformat_list):

    for geometry in _geoformat_list:
        geometry_to_geojson(geometry)


def wkt_to_geometry_loop(_wkt_list):

    for geometry in _wkt_list:
        wkt_to_geometry(geometry, bbox=False)


def geometry_to_wkt_loop(_geoformat_list):

    for geometry in _geoformat_list:
        geometry_to_wkt(geometry)


def wkb_to_geometry_loop(_wkb_list):

    for geometry in _wkb_list:
        wkb_to_geometry(geometry, bbox=False)


def geometry_to_wkb_loop(_geoformat_list):

    for geometry in _geoformat_list:
        geometry_to_wkb(geometry)


# shapely versus other format
def geojson_to_shapely_geometry_loop(_geojson_list):

    for geom in _geojson_list:
        shape(geom)


def shapely_geometry_to_geojson_loop(_shapely_list):

    for geom in _shapely_list:
        mapping(geom)


def wkt_to_shapely_geometry_loop(_wkt_list):

    for geom in _wkt_list:
        wkt_loads(geom)


def shapely_geometry_to_wkt_loop(_shapely_list):

    for geom in _shapely_list:
        wkt_dumps(geom)


def wkb_to_shapely_geometry_loop(_wkb_list):

    for geom in _wkb_list:
        wkb_loads(geom)


def shapely_geometry_to_wkb_loop(_shapely_list):

    for geom in _shapely_list:
        wkb_dumps(geom)


# ogr versus other format
def geojson_to_ogr_geometry_loop(_geojson_list):

    for geom in _geojson_list:
        ogr.CreateGeometryFromJson(str(geom))


def ogr_geometry_to_geojson_loop(_ogr_list):

    for geom in _ogr_list:
        geom.ExportToJson()


def wkt_to_ogr_geometry_loop(_wkt_list):

    for geom in _wkt_list:
        ogr.CreateGeometryFromWkt(geom)


def ogr_geometry_to_wkt_loop(_ogr_list):

    for geom in _ogr_list:
        geom.ExportToWkt()


def wkb_to_ogr_geometry_loop(_wkb_list):

    for geom in _wkb_list:
        ogr.CreateGeometryFromWkb(geom)


def ogr_geometry_to_wkb_loop(_ogr_list):

    for geom in _ogr_list:
        geom.ExportToWkb()



# # geoformat
# geojson_to_geometry_loop(geojson_list)
# geometry_to_geojson_loop(geoformat_list)
# wkt_to_geometry_loop(wkt_list)
# geometry_to_wkt_loop(geoformat_list)
# wkb_to_geometry_loop(wkb_list)
# geometry_to_wkb_loop(geoformat_list)
#
# # shapely
# geojson_to_shapely_geometry_loop(geojson_list)
# shapely_geometry_to_geojson_loop(shapely_list)
# wkt_to_shapely_geometry_loop(wkt_list)
# shapely_geometry_to_wkt_loop(shapely_list)
# wkb_to_shapely_geometry_loop(wkb_list)
# shapely_geometry_to_wkb_loop(shapely_list)
#
# # ogr
# geojson_to_ogr_geometry_loop(geojson_list)
# ogr_geometry_to_geojson_loop(ogr_list)
# wkt_to_ogr_geometry_loop(wkt_list)
# ogr_geometry_to_wkt_loop(ogr_list)
# wkb_to_ogr_geometry_loop(wkb_list)
# ogr_geometry_to_wkb_loop(ogr_list)


def perf_test_geoformat(nb_iteration):

    now_loop = time.time()
    for i in range(nb_iteration):
        # geoformat
        geojson_to_geometry_loop(geojson_list)
        geometry_to_geojson_loop(geoformat_list)
        wkt_to_geometry_loop(wkt_list)
        geometry_to_wkt_loop(geoformat_list)
        wkb_to_geometry_loop(wkb_list)
        geometry_to_wkb_loop(geoformat_list)

    return time.time() - now_loop


def perf_test_shapely(nb_iteration):

    now_loop = time.time()
    for i in range(nb_iteration):
        # shapely
        geojson_to_shapely_geometry_loop(geojson_list)
        shapely_geometry_to_geojson_loop(shapely_list)
        wkt_to_shapely_geometry_loop(wkt_list)
        shapely_geometry_to_wkt_loop(shapely_list)
        wkb_to_shapely_geometry_loop(wkb_list)
        shapely_geometry_to_wkb_loop(shapely_list)

    return time.time() - now_loop


def perf_test_ogr(nb_iteration):

    now_loop = time.time()
    for i in range(nb_iteration):
        # ogr
        geojson_to_ogr_geometry_loop(geojson_list)
        ogr_geometry_to_geojson_loop(ogr_list)
        wkt_to_ogr_geometry_loop(wkt_list)
        ogr_geometry_to_wkt_loop(ogr_list)
        wkb_to_ogr_geometry_loop(wkb_list)
        ogr_geometry_to_wkb_loop(ogr_list)

    return time.time() - now_loop


nb_it = 10000
from shapely import speedups
speedups.enable()
print('Shapely Speedup :', speedups.enabled)
print()
print('geoformat', perf_test_geoformat(nb_it))
print('ogr', perf_test_ogr(nb_it))
print('shapefy', perf_test_shapely(nb_it))