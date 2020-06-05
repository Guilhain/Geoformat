import random
import warnings

from osgeo import ogr
from tests.data.geometries import (
    POINT,
    MULTIPOINT,
    LINESTRING,
    MULTILINESTRING,
    POLYGON,
    MULTIPOLYGON,
    GEOMETRYCOLLECTION,
    POINT_WKB_BIG_ENDIAN,
    LINESTRING_WKB_BIG_ENDIAN,
    POLYGON_WKB_BIG_ENDIAN,
    MULTIPOINT_WKB_BIG_ENDIAN,
    MULTILINESTRING_WKB_BIG_ENDIAN,
    MULTIPOLYGON_WKB_BIG_ENDIAN,
    GEOMETRYCOLLECTION_WKB_BIG_ENDIAN,
    MULTIPOINT_WKB_VARYING_ENDIAN,
    MULTILINESTRING_WKB_VARYING_ENDIAN,
    MULTIPOLYGON_WKB_VARYING_ENDIAN,
    GEOMETRYCOLLECTION_WKB_VARYING_ENDIAN,
)

from geoformat import multi_geometry_to_single_geometry
from geoformat import wkb_to_geometry, geometry_to_wkb

import time
from shapely.geometry import shape
from shapely.wkb import dumps as wkb_dumps, loads as wkb_loads


def testing_geom(input_geometry):

    no_error = True
    geometry_wkb_big_endian = geometry_to_wkb(geometry=input_geometry, endian_big=True)
    if not geometry_wkb_big_endian:
        no_error = False
        warnings.warn("geometry_to_wkb -> big endian NOK")
    geometry_wkb_little_endian = geometry_to_wkb(
        geometry=input_geometry, endian_big=False
    )
    if not geometry_wkb_little_endian:
        no_error = False
        warnings.warn("geometry_to_wkb -> little endian NOK")
    # convert in OGR geom
    ogr_geom_big_endian = ogr.CreateGeometryFromWkb(geometry_wkb_big_endian)
    if not ogr_geom_big_endian:
        no_error = False
        warnings.warn("CreateGeometryFromWkb -> big endian NOK ")
    ogr_geom_little_endian = ogr.CreateGeometryFromWkb(geometry_wkb_little_endian)
    if not ogr_geom_little_endian:
        no_error = False
        warnings.warn("CreateGeometryFromWkb -> little endian NOK ")

    # convert in geoformat geom
    geometry_from_big = wkb_to_geometry(geometry_wkb_big_endian)
    if not geometry_from_big:
        no_error = False
        warnings.warn("wkb_to_geometry > big endian NOK")
    geometry_from_little = wkb_to_geometry(geometry_wkb_little_endian)
    if not geometry_from_little:
        no_error = False
        warnings.warn("wkb_to_geometry > big little NOK")

    # convert in OGR geom
    ogr_geom_big_endian = ogr.CreateGeometryFromJson(str(geometry_from_big))
    if not ogr_geom_big_endian:
        no_error = False
        warnings.warn("CreateGeometryFromJson -> big endian NOK")
    ogr_geom_little_endian = ogr.CreateGeometryFromJson(str(geometry_from_little))
    if not ogr_geom_little_endian:
        no_error = False
        warnings.warn("CreateGeometryFromJson -> little endian NOK")

    if no_error:
        return "{geometry_type} OK".format(geometry_type=input_geometry["type"])
    else:
        return warnings.warn(
            "{geometry_type} NOK".format(geometry_type=input_geometry["type"])
        )


def testing_varying_endian(varying_wkb, geometry):

    if wkb_to_geometry(varying_wkb) != geometry:
        return_value = warnings.warn("wkb_to_geometry -> not working for {geometry}")
    else:
        return_value = "{geometry} varying endian OK"

    return return_value.format(geometry=geometry["type"])


if __name__ == "__main__":
    print("TEST")
    print(testing_geom(POINT))
    print(testing_geom(LINESTRING))
    print(testing_geom(POLYGON))
    print(testing_geom(MULTIPOINT))
    print(testing_geom(MULTILINESTRING))
    print(testing_geom(MULTIPOLYGON))
    print(testing_geom(GEOMETRYCOLLECTION))
    print(testing_varying_endian(MULTIPOINT_WKB_VARYING_ENDIAN, MULTIPOINT))
    print(testing_varying_endian(MULTILINESTRING_WKB_VARYING_ENDIAN, MULTILINESTRING))
    print(testing_varying_endian(MULTIPOLYGON_WKB_VARYING_ENDIAN, MULTIPOLYGON))
    print(testing_varying_endian(GEOMETRYCOLLECTION_WKB_VARYING_ENDIAN, GEOMETRYCOLLECTION))
    print("\n")
    print("PERF TEST")

    it = 100000
    geometry_list = [
        POINT,
        LINESTRING,
        POLYGON,
        MULTIPOINT,
        MULTILINESTRING,
        MULTIPOLYGON,
        GEOMETRYCOLLECTION,
    ]
    geometry_wkb_list = [
        POINT_WKB_BIG_ENDIAN,
        LINESTRING_WKB_BIG_ENDIAN,
        POLYGON_WKB_BIG_ENDIAN,
        MULTIPOINT_WKB_BIG_ENDIAN,
        MULTILINESTRING_WKB_BIG_ENDIAN,
        MULTIPOLYGON_WKB_BIG_ENDIAN,
        GEOMETRYCOLLECTION_WKB_BIG_ENDIAN,
    ]
    geometry_ogr_list = [
        ogr.CreateGeometryFromJson(str(geometry)) for geometry in geometry_list
    ]
    geometry_shapely_list = [shape(geometry) for geometry in geometry_list]

    now = time.time()
    for i in range(it):
        for geometry in geometry_list:
            geometry_to_wkb(geometry)
    print("time to geometry_to_wkb", time.time() - now)

    now = time.time()
    for i in range(it):
        for geometry_wkb in geometry_wkb_list:
            wkb_to_geometry(geometry_wkb)
    print("time to wkb_to_geometry", time.time() - now)

    now = time.time()
    for i in range(it):
        for geometry_ogr in geometry_ogr_list:
            ogr.CreateGeometryFromJson(geometry_ogr.ExportToJson())
    print("ogr", time.time() - now)

    now = time.time()
    for i in range(it):
        for geometry_shapely in geometry_shapely_list:
            wkb_loads(wkb_dumps(geometry_shapely))

    print("shapely wkb geom", time.time() - now)

    now = time.time()
    for i in range(it):
        for geometry in geometry_list:
            wkb_to_geometry(geometry_to_wkb(geometry))
    print("geoformat", time.time() - now)

    # # create wired endian geometries
    # native_geometry = geometry_to_wkb(GEOMETRYCOLLECTION)
    # wired_geometry = native_geometry[:9]
    # for geometry_in_collection in GEOMETRYCOLLECTION["geometries"]:
    #     geoformat_geom = geometry_in_collection
    #     if "Multi" in geoformat_geom["type"]:
    #         native_geometry = geometry_to_wkb(geoformat_geom)
    #         wired_geometry += native_geometry[:9]
    #         for geometry in multi_geometry_to_single_geometry(geoformat_geom):
    #             endian_big = True
    #             if random.random() > 0.5:
    #                 endian_big = False
    #             geometry_wkb = geometry_to_wkb(geometry, endian_big=endian_big)
    #             basic_geometry_wkb = geometry_to_wkb(geometry)
    #             if geometry_wkb != basic_geometry_wkb:
    #                 print("multi diffrent !")
    #             wired_geometry += geometry_wkb
    #     else:
    #         endian_big = True
    #         if random.random() > 0.5:
    #             endian_big = False
    #         geometry_wkb = geometry_to_wkb(geoformat_geom, endian_big=endian_big)
    #         basic_geometry_wkb = geometry_to_wkb(geometry)
    #         if geometry_wkb != basic_geometry_wkb:
    #             print("simple diffrent !")
    #
    #         wired_geometry += geometry_wkb
    #
    # print(native_geometry)
    # print(wired_geometry)
    # if (
    #     eval((ogr.CreateGeometryFromWkb(wired_geometry)).ExportToJson())
    #     != GEOMETRYCOLLECTION
    # ):
    #     print("error", (ogr.CreateGeometryFromWkb(wired_geometry)).ExportToJson())
    # else:
    #     print("OK", eval((ogr.CreateGeometryFromWkb(wired_geometry)).ExportToJson()))
