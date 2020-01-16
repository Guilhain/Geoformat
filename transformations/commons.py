import copy

from geoformat import GEOFORMAT_GEOMETRY_TYPE, geojson_to_ogr_geom, ogr_geom_to_geojson
from transformations.bbox import coordinates_to_bbox, bbox_union

GEOMETRY_TYPE = {
    "25Bit": -2147483648,
    "25DBit": -2147483648,
    "CircularString": 8,
    "CircularStringM": 2008,
    "CircularStringZ": 1008,
    "CircularStringZM": 3008,
    "CompoundCurve": 9,
    "CompoundCurveM": 2009,
    "CompoundCurveZ": 1009,
    "CompoundCurveZM": 3009,
    "Curve": 13,
    "CurveM": 2013,
    "CurvePolygon": 10,
    "CurvePolygonM": 2010,
    "CurvePolygonZ": 1010,
    "CurvePolygonZM": 3010,
    "CurveZ": 1013,
    "CurveZM": 3013,
    "GeometryCollection": 7,
    "GeometryCollection25D": -2147483641,
    "GeometryCollectionM": 2007,
    "GeometryCollectionZM": 3007,
    "LineString": 2,
    "LineString25D": -2147483646,
    "LineStringM": 2002,
    "LineStringZM": 3002,
    "LinearRing": 101,
    "MultiCurve": 11,
    "MultiCurveM": 2011,
    "MultiCurveZ": 1011,
    "MultiCurveZM": 3011,
    "MultiLineString": 5,
    "MultiLineString25D": -2147483643,
    "MultiLineStringM": 2005,
    "MultiLineStringZM": 3005,
    "MultiPoint": 4,
    "MultiPoint25D": -2147483644,
    "MultiPointM": 2004,
    "MultiPointZM": 3004,
    "MultiPolygon": 6,
    "MultiPolygon25D": -2147483642,
    "MultiPolygonM": 2006,
    "MultiPolygonZM": 3006,
    "MultiSurface": 12,
    "MultiSurfaceM": 2012,
    "MultiSurfaceZ": 1012,
    "MultiSurfaceZM": 3012,
    "NDR": 1,
    "None": 100,
    "Point": 1,
    "Point25D": -2147483647,
    "PointM": 2001,
    "PointZM": 3001,
    "Polygon": 3,
    "Polygon25D": -2147483645,
    "PolygonM": 2003,
    "PolygonZM": 3003,
    "PolyhedralSurface": 15,
    "PolyhedralSurfaceM": 2015,
    "PolyhedralSurfaceZ": 1015,
    "PolyhedralSurfaceZM": 3015,
    "Surface": 14,
    "SurfaceM": 2014,
    "SurfaceZ": 1014,
    "SurfaceZM": 3014,
    "TIN": 16,
    "TINM": 2016,
    "TINZ": 1016,
    "TINZM": 3016,
    "Triangle": 17,
    "TriangleM": 2017,
    "TriangleZ": 1017,
    "TriangleZM": 3017,
    "Unknown": 0,
    "XDR": 0,
}


def geoformat_geom_type_to_ogr_geom_type(geoformat_geom_type):
    """
    Make transformation between Geoformat geometry type to OGR geometry type

    :param geoformat_geom_type: (str) Geoformat geometry type
    :return: (int) ogr geom type correspondance
    """
    if geoformat_geom_type.upper() == 'GEOMETRY':  # Geometry
        return 0
    if geoformat_geom_type.upper() == 'POINT25D':  # Point25D
        return GEOMETRY_TYPE["Point25D"]
    if geoformat_geom_type.upper() == 'LINESTRING25D':  # LineString25D
        return GEOMETRY_TYPE["LineString25D"]
    if geoformat_geom_type.upper() == 'POLYGON25D':  # Polygon25D
        return GEOMETRY_TYPE["Polygon25D"]
    if geoformat_geom_type.upper() == 'MULTIPOINT25D':  # MultiPoint25D
        return GEOMETRY_TYPE["MultiPoint25D"]
    if geoformat_geom_type.upper() == 'MULTILINESTRING25D':  # MultiLineString25D
        return GEOMETRY_TYPE["MultiLineString25D"]
    if geoformat_geom_type.upper() == 'MULTIPOLYGON25D':  # MultiPolygon25D
        return GEOMETRY_TYPE["MultiPolygon25D"]
    if geoformat_geom_type.upper() == 'POINT':  # Point
        return GEOMETRY_TYPE["Point"]
    if geoformat_geom_type.upper() == 'LINESTRING':  # LineString
        return GEOMETRY_TYPE["LineString"]
    if geoformat_geom_type.upper() == 'POLYGON':  # Polygon
        return GEOMETRY_TYPE["Polygon"]
    if geoformat_geom_type.upper() == 'MULTIPOINT':  # MultiPoint
        return GEOMETRY_TYPE["MultiPoint"]
    if geoformat_geom_type.upper() == 'MULTILINESTRING':  # MultiLineString
        return GEOMETRY_TYPE["MultiLineString"]
    if geoformat_geom_type.upper() == 'MULTIPOLYGON':  # MultiPolygon
        return GEOMETRY_TYPE["MultiPolygon"]
    if geoformat_geom_type.upper() == 'GEOMETRYCOLLECTION':  # GeometryCollection
        return GEOMETRY_TYPE["GeometryCollection"]
    if geoformat_geom_type.upper() == 'NO GEOMETRY':  # No Geometry
        return GEOMETRY_TYPE["None"]


def ogr_geom_type_to_geoformat_geom_type(ogr_geom_type):
    """
    Make transformation between OGR to Geoformat geometry type

    :param ogr_geom_type: (int) OGR geometry type
    :return: (str) Geoformat geometry type
    """
    if ogr_geom_type == 0:
        return 'Geometry'
    if ogr_geom_type == GEOMETRY_TYPE['Point25D']:
        return 'Point25D'
    if ogr_geom_type == GEOMETRY_TYPE['LineString25D']:
        return 'LineString25D'
    if ogr_geom_type == -GEOMETRY_TYPE['Polygon25D']:
        return 'Polygon25D'
    if ogr_geom_type == GEOMETRY_TYPE['MultiPoint25D']:
        return 'MultiPoint25D'
    if ogr_geom_type == GEOMETRY_TYPE['MultiLineString25D']:
        return 'MultiLineString25D'
    if ogr_geom_type == GEOMETRY_TYPE['MultiPolygon25D']:
        return 'MultiPolygon25D'
    if ogr_geom_type == GEOMETRY_TYPE['Point']:
        return 'Point'
    if ogr_geom_type == GEOMETRY_TYPE['LineString']:
        return 'LineString'
    if ogr_geom_type == GEOMETRY_TYPE['Polygon']:
        return 'Polygon'
    if ogr_geom_type == GEOMETRY_TYPE['MultiPoint']:
        return 'MultiPoint'
    if ogr_geom_type == GEOMETRY_TYPE['MultiLineString']:
        return 'MultiLineString'
    if ogr_geom_type == GEOMETRY_TYPE['MultiPolygon']:
        return 'MultiPolygon'
    if ogr_geom_type == GEOMETRY_TYPE['GeometryCollection']:
        return 'GeometryCollection'
    if ogr_geom_type == GEOMETRY_TYPE['None']:
        return 'No Geometry'


def upgrade_geometry(geometry, geometry_type_filter=None):
    """
    Transform a given geometry to a GeometryCollection, all inside geometries are transformed to MULTI geometries
    """
    if isinstance(geometry, dict):
        if geometry['type'].upper() == 'GEOMETRYCOLLECTION':
            geometry_list = geometry['geometries']
        else:
            geometry_list = [geometry]
    else:
        raise ValueError("geometry shall be a dict")

    if geometry_type_filter:
        if isinstance(geometry_type_filter, str):
            geometry_type_filter = {geometry_type_filter.upper()}
        elif isinstance(geometry_type_filter, (list, tuple, set)):
            geometry_type_filter = set(geometry_type_filter)
        else:
            print('geometry_type_filter must be a geometry type or a list of geometry type')
    else:
        geometry_type_filter = GEOFORMAT_GEOMETRY_TYPE

    result_geometry_list = []
    for geometry in geometry_list:
        if geometry['type'].upper() in geometry_type_filter:
            result_geometry = dict(geometry)
            if 'MULTI' not in result_geometry['type'].upper():
                result_geometry['coordinates'] = [result_geometry['coordinates']]
                result_geometry['type'] = 'Multi' + result_geometry['type']
            result_geometry_list.append(result_geometry)

    return {'type': 'GeometryCollection', 'geometries': result_geometry_list}


def coordinates_to_point(coordinates):
    """
    With geometry coordinates this function return each point individually in iterator
    :param coordinates
    :yield point coordinate
    """

    if isinstance(coordinates[0], (int, float)):
        yield coordinates
    else:
        for inner_coordinates in coordinates:
            for point in coordinates_to_point(inner_coordinates):
                yield point


def multi_geom_to_single_geom(geometry):
    """
    Iterator in given geometry and send single geometry (Point, LineString, Polygon) if geometry is a multigeometry.
    Works with GeometryCollection
    """

    if geometry['type'].upper() == 'GEOMETRYCOLLECTION':  # 'GeometryCollection'
        for inside_geometry in geometry['geometries']:
            for single_geom in multi_geom_to_single_geom(inside_geometry):
                yield single_geom

    elif geometry['type'].upper() in ['MULTIPOINT', 'MULTILINESTRING',
                                      'MULTIPOLGYON']:  # ['MultiPoint', 'MultiLineString', 'MultiPolygon']
        if geometry['type'].upper() == 'MULTIPOINT':  # 'MultiPoint'
            single_geometry_type = 'POINT'  # Point
        elif geometry['type'].upper() == 'MULTILINESTRING':  # 'MultiLineString'
            single_geometry_type = 'LINESTRING'  # 'LineString'
        else:
            single_geometry_type = 'POLYGON'  # 'Polygon'

        multi_coordinates = geometry['coordinates']
        for coordinates in multi_coordinates:
            yield {'type': single_geometry_type, 'coordinates': coordinates}

    else:
        yield geometry


def multi_to_single_geom(geometry, bbox=True):
    """
        This function explode a given multi part geometry to single part geometry
    """

    # if geometry collection
    if geometry['type'].upper() == 'GEOMETRYCOLLECTION':  # 'GeometryCollection'
        for under_geom in geometry['geometries']:
            for under_geom_in_under_geom in multi_to_single_geom(under_geom, bbox=bbox):
                yield under_geom_in_under_geom
    # for others geometries
    else:
        # if multipart geometry
        if geometry['type'].upper() in ['MULTIPOINT', 'MULTILINESTRING',
                                        'MULTIPOLYGON']:  # ['MultiPoint', 'MultiLineString', 'MultiPolygon']
            if geometry['type'].upper() == 'MULTIPOINT':  # 'MultiPoint'
                new_geometry = {'type': 'Point'}
            elif geometry['type'].upper() == 'MULTILINESTRING':  # 'MultiLineString'
                new_geometry = {'type': 'LineString'}
            elif geometry['type'].upper() == 'MULTIPOLYGON':  # 'MultiPolygon'
                new_geometry = {'type': 'Polygon'}

            coordinates = geometry['coordinates']
            for under_geom in coordinates:
                return_geometry = dict(new_geometry)
                return_geometry['coordinates'] = under_geom
                if bbox:
                    return_geometry['bbox'] = coordinates_to_bbox(under_geom)
                yield return_geometry

        # if yet single geometry
        else:
            yield geometry


def multi_to_single_geom_layer(geolayer):
    # creation de l'output en copiant les metadata de l'input
    geolayer_out = copy.deepcopy(geolayer)

    del geolayer_out['features']
    if geolayer['metadata']['geometry_ref']['type'].upper() == 'MULTIPOINT':  # 'MultiPoint'
        geolayer_out['metadata']['geometry_ref']['type'] = 'Point'
    elif geolayer['metadata']['geometry_ref']['type'].upper() == 'MULTILINESTRING':  # 'MultiLineString'
        geolayer_out['metadata']['geometry_ref']['type'] = 'LineString'
    elif geolayer['metadata']['geometry_ref']['type'].upper() == 'MULTIPOLYGON':  # 'MultiPolygon'
        geolayer_out['metadata']['geometry_ref']['type'] = 'Polygon'

    # boucle et transformation des géométries multi part en single part
    new_i_feat = 0
    geolayer_out['features'] = {}
    for i_feat in geolayer['features']:

        feature = geolayer['features'][i_feat]
        # if feature is serialized
        if 'feature_serialize' in geolayer['metadata']:
            if geolayer['metadata']['feature_serialize']:
                feature = eval(feature)

        geometry = feature['geometry']
        for new_geometry in multi_to_single_geom(geometry):
            new_feature = {'attributes': feature['attributes'],
                           'geometry': new_geometry}

            # if feature is serialized
            if 'feature_serialize' in geolayer['metadata']:
                if geolayer['metadata']['feature_serialize']:
                    new_feature = str(new_feature)

            geolayer_out['features'][new_i_feat] = new_feature
            new_i_feat += 1

    return geolayer_out


def merge_geometries(geom_a, geom_b, bbox=True):
    """
    Return a merging geometry result of adding two differents geometries
    !! Be careful this function does not "union" two geometries but merge two geometries !!

    Merging Table :

        Single AND Single
            Point + Point = MultiPoint
            LineString + LineString = MultiLineString
            Polygon + Polygon = MultiPolygon

        Single AND Multi
            Point + MultiPoint = MultiPoint
            LineString  + MultiLineString = MultiLineString
            Polygon + MultiPolygon = MultiPolygon

        Mixed Geometries Types and GeometryCollection
            Point + Polygon = GeometryCollection(Point, Polygon)
            GeometryCollection(Polygon + LineString) + LineSting = GeometryCollection(Polygon + MultiLineString)
            GeometryCollection(MultiPolygon, LineString), GeometryCollection(MultiPoint, LineString)
                = GeometryCollection(MultiPolygon, MultiLineString, MultiPoint)

    How does it works ?

        - first if geometry categories are the same
        - if geometry categories are differents or GeometryCollection
            We will have a GeometryCollection

    If bbox : +5 % time

    """
    new_geom = {}

    # if same geometry category (Point, MultiPoint), (LineString, MultiLineString), (Polygon, MultiPolygon)
    if geom_a['type'].replace('Multi', '') == geom_b['type'].replace('Multi', '') \
            and geom_a['type'] != 'GeometryCollection' \
            and geom_b['type'] != 'GeometryCollection':
        new_geom['type'] = str(geom_a['type'])
        new_geom['coordinates'] = list(geom_a['coordinates'])

        if 'Multi' in new_geom['type']:
            if 'Multi' in geom_b['type']:
                for geom_coordinates in geom_b['coordinates']:
                    new_geom['coordinates'].append(geom_coordinates)
            else:
                new_geom['coordinates'].append(geom_b['coordinates'])

        else:
            new_geom['type'] = 'Multi' + new_geom['type']
            if 'Multi' in geom_b['type']:
                geom = [new_geom['coordinates']]
                for geom_coordinates in geom_b['coordinates']:
                    geom.append(geom_coordinates)
                new_geom['coordinates'] = geom
            else:
                new_geom['coordinates'] = [new_geom['coordinates'], geom_b['coordinates']]
    else:
        # new_geom['type'] = 'GeometryCollection'
        if geom_a['type'] == 'GeometryCollection' and geom_b['type'] == 'GeometryCollection':
            # first loop on geom_a geometries
            for i_a, geojson_geometrie_a in enumerate(geom_a['geometries']):
                if i_a == 0:
                    new_geom = geojson_geometrie_a
                else:

                    new_geom = merge_geometries(new_geom, geojson_geometrie_a, bbox=bbox)

            # add geom_ b geometries
            for geojson_geometrie_b in geom_b['geometries']:
                new_geom = merge_geometries(new_geom, geojson_geometrie_b, bbox=bbox)

        elif geom_a['type'] == 'GeometryCollection' or geom_b['type'] == 'GeometryCollection':
            if geom_a['type'] == 'GeometryCollection':
                ori_geom_collect = dict(geom_a)
                ori_geom_simple = dict(geom_b)
            else:
                ori_geom_collect = dict(geom_b)
                ori_geom_simple = dict(geom_a)

            # first loop on ori_geom_collect geometries
            for i_a, geojson_geometrie_a in enumerate(ori_geom_collect['geometries']):
                if i_a == 0:
                    new_geom = geojson_geometrie_a
                else:
                    new_geom = merge_geometries(new_geom, geojson_geometrie_a, bbox=bbox)

            added_geom = False
            # then we see if ori_geom_simple as similar geom type in ori_geom_collect else we had
            for i_geom, geojson_geom in enumerate(new_geom['geometries']):
                if geojson_geom['type'].replace('Multi', '') == ori_geom_simple['type'].replace('Multi', ''):
                    replace_geom = merge_geometries(geojson_geom, ori_geom_simple)
                    new_geom['geometries'][i_geom] = replace_geom
                    added_geom = True
                    # end loop
                    break

            if not added_geom:
                # if not break we had ori_geom_simple to new_geom GEOMETRYCOLLECTION
                new_geom['geometries'] = new_geom['geometries'] + [dict(ori_geom_simple)]

        else:
            new_geom['type'] = 'GeometryCollection'
            new_geom['geometries'] = [dict(geom_a), dict(geom_b)]

    # recompute bbox
    if bbox:
        if new_geom['type'] == 'GeometryCollection':
            for i_geom, geom in enumerate(new_geom['geometries']):
                geom_bbox = coordinates_to_bbox(geom['coordinates'])
                new_geom['geometries'][i_geom]['bbox'] = geom_bbox
                if i_geom == 0:
                    geom_coll_extent = geom_bbox
                else:
                    geom_coll_extent = bbox_union(geom_coll_extent, geom_bbox)

            new_geom['bbox'] = geom_coll_extent

        else:
            new_geom['bbox'] = coordinates_to_bbox(new_geom['coordinates'])
    else:
        if 'bbox' in new_geom:
            del new_geom['bbox']

        if new_geom['type'] == 'GeometryCollection':

            for i_geom, geom in enumerate(new_geom['geometries']):
                if 'bbox' in geom:
                    del new_geom['geometries'][i_geom]['bbox']

    return new_geom


def geometry_to_geometry_collection(geometry, geometry_type_filter=None, bbox=True):
    """ Transform a geometry to GeometryCollection

    :param geometry:
    :param geometry_type_filter:
    :param bbox:
    :return:
    """
    if geometry_type_filter:
        if isinstance(geometry_type_filter, str):
            geometry_type_filter = {geometry_type_filter.upper()}
        elif isinstance(geometry_type_filter, (list, tuple, set)):
            set_geom_type = set([])
            for geometry_type in geometry_type_filter:
                set_geom_type.update({geometry_type.upper()})
            geometry_type_filter = set_geom_type
        else:
            print('geometry_type_filter must be a geometry type or a list of geometry type')
    else:
        geometry_type_filter = GEOFORMAT_GEOMETRY_TYPE

    geometry_type = geometry['type']
    if geometry_type.upper() != 'GEOMETRYCOLLECTION':
        if geometry_type.upper() in geometry_type_filter:
            geometry_collection = {'type': 'GeometryCollection', 'geometries': [geometry]}
            if bbox:
                if 'bbox' in geometry:
                    bbox = geometry['bbox']
                else:
                    bbox = coordinates_to_bbox(geometry['coordinates'])
                geometry_collection['bbox'] = bbox

            return geometry_collection
        else:
            print('geometry type non compatible with geometry in geoformat :', geometry_type_filter )

    if geometry_type.upper() == 'GEOMETRYCOLLECTION':
        geometry_list = []
        if bbox:
            bbox_geometry_collection = None
        for geometry in geometry['geometries']:
            if geometry['type'].upper() in geometry_type_filter:
                if bbox:
                    if 'bbox' not in geometry:
                        bbox = coordinates_to_bbox(geometry['coordinates'])
                        if not bbox_geometry_collection:
                            bbox_geometry_collection = bbox
                        else:
                            bbox_geometry_collection = bbox_union(bbox_geometry_collection, bbox)
                        geometry['bbox'] = bbox

                geometry_list.append(geometry)
        geometry_collection = {'type': 'GeometryCollection', 'geometries': geometry_list}
        if bbox:
            geometry_collection['bbox'] = bbox_geometry_collection

        return geometry_collection


def line_merge(geometry, bbox=True):
    """
    Returns a (set of) LineString(s) formed by sewing together the constituent line work of a MULTILINESTRING.

    """

    def merge_loop_over_single_linestring(multilinestring):
        """
        This function define :
            * start_dict store each start point of a line part -> at each point you store the geom position in
            coordinates list.
            * end_dict store each end point point of a line part -> at each point you store the geom position in
            coordinates list.

            * hub_point with this two dictionaries we create hub_point that store for each unique point the counting
            number of times this point appears in the multinlinestring.

            * we loop on each point in hub point and we try to know, if this point appears in two line, its position
            (start / end) for each of the lines to which it belongs. At this time you have 3 possibilities :
                # 2 points in start_dict
                # 2 points in end_dict
                # 1 point in start_dict and 1 point in end_dict

                * we initialize some variables :
                    [before loop}
                    - final_coordinates (list) [before loop] : store each part to create a new geometry in output.
                    - computed_idx_geom (set) [before loop] : for each point on which we loop we store the under
                     geometry index.
                    - reloop (bool) [before loop] : if condition above (pass_point is True) then reloop is True.

                    [reinitialize at each loop step's]
                    - for_point_computed_idx_geom : store for each of two points the under geometry index. If we have
                    just one index inside it means we've processed a line that starts and ends at the same place
                    (a loop). In this case we do not in this case we don't change the geometry.
                    - result_part_coordinates (list) : store part new geometry.
                    - pass_point (bool) : if the geometry to which the point belongs has already been modified,
                     then it is not modified and pass_point is True.

                for each of 3 possibilites we create a new under geometry (result_part_coordinates) that we store step
                by step in final_ordinates if pass_point is False and for_point_computed_idx_geom.

            * Then we recreate a new geometry with data in final_coordinates and we add non concerned, by merging, geometries (geometries
            that are'nt in computed_idx_geom.
        """

        start_dict = {}
        end_dict = {}
        single_geom_list = list(multi_to_single_geom(multilinestring, bbox=False))

        for i_part_geom, single_geom in enumerate(single_geom_list):
            # begin
            start_point = tuple(single_geom['coordinates'][0])
            try:
                start_dict[start_point].update({i_part_geom})
            except KeyError:
                start_dict[start_point] = {i_part_geom}

            # end
            end_point = tuple(single_geom['coordinates'][-1])
            try:
                end_dict[end_point].update({i_part_geom})
            except KeyError:
                end_dict[end_point] = {i_part_geom}

            # count points occurrence
            # if count > 2 then we cannot merge geometries
            hub_point = {point: len(start_dict[point]) for point in start_dict}
            for end_point in end_dict:
                if end_point in hub_point:
                    hub_point[end_point] = hub_point[end_point] + len(end_dict[end_point])
                else:
                    hub_point[end_point] = len(end_dict[end_point])

        computed_idx_geom = set([])
        final_coordinates = []
        reloop = False

        for i_point, point in enumerate(hub_point):
            if hub_point[point] == 2:
                # here three configuration are possible
                # 2 points in start_dict
                # 2 points in end_dict
                # 1 point in start_dict and 1 point in end_dict
                # As it possible to have a point in both dict (third configuration) and a point is always located between
                # end of first geom and begin of second geom we begin with end_dict then start_dict

                result_part_coordinates = []
                pass_point = False
                for_point_computed_idx_geom = set([])
                if point in end_dict:
                    if end_dict[point] & computed_idx_geom:
                        reloop = True
                        pass_point = True
                    else:
                        for i_idx, i_part_geom in enumerate(end_dict[point]):
                            for_point_computed_idx_geom.update({i_part_geom})
                            geom = multilinestring['coordinates'][i_part_geom]
                            if i_idx == 0:
                                result_part_coordinates += geom
                            else:
                                # reverse geom
                                geom.reverse()
                                # add to result
                                result_part_coordinates = result_part_coordinates + geom[1:]

                if point in start_dict:
                    if start_dict[point] & computed_idx_geom:
                        reloop = True
                        pass_point = True
                    else:
                        for i_idx, i_part_geom in enumerate(start_dict[point]):
                            # add i_part_geom to computed_idx_geom
                            for_point_computed_idx_geom.update({i_part_geom})
                            geom = multilinestring['coordinates'][i_part_geom]
                            if i_idx == 0:
                                result_part_coordinates += geom[1:]
                            else:
                                # reverse geom
                                geom.reverse()
                                # add to result
                                result_part_coordinates = geom + result_part_coordinates

                # add result_part_coordinates to final_coordinates
                if result_part_coordinates and not pass_point:
                    if len(for_point_computed_idx_geom) == 2:
                        final_coordinates.append(result_part_coordinates)
                    else:
                        i_part_geom = list(for_point_computed_idx_geom)[0]
                        geom = multilinestring['coordinates'][i_part_geom]
                        final_coordinates.append(geom)

                # if this point is not passing we add geom part in computed_idx_geom
                if not pass_point:
                    computed_idx_geom.update(for_point_computed_idx_geom)

        # add non-computed idx geom
        for i_part_geom, single_geom in enumerate(single_geom_list):
            if not {i_part_geom} & computed_idx_geom:
                final_coordinates.append(single_geom['coordinates'])

        if len(final_coordinates) == 1:
            final_geometry = {'type': 'LineString', 'coordinates': final_coordinates[0]}
            # we do not have to reloop
            reloop = False
        else:
            final_geometry = {'type': 'MultiLineString', 'coordinates': final_coordinates}

        if reloop:
            return merge_loop_over_single_linestring(final_geometry)
        else:
            return final_geometry

    # save bbox info
    if bbox and 'bbox' in geometry:
        bbox = geometry['bbox']
    # force input geometry to geometry collection
    geometry_collection = geometry_to_geometry_collection(geometry)
    # loop on each geometry
    new_geometry_collection = {'type': 'GeometryCollection', 'geometries': list(geometry_collection['geometries'])}
    for i_geom, geometry in enumerate(geometry_collection['geometries']):
        # if there is linestring in geometry type we launch a line_merge
        if "MULTILINESTRING" in geometry['type'].upper():
            merged_geometry = merge_loop_over_single_linestring(geometry)
        else:
            merged_geometry = geometry
        new_geometry_collection['geometries'][i_geom] = merged_geometry

    # return output
    if len(new_geometry_collection['geometries']) > 1:
        if bbox:
            new_geometry_collection['bbox'] = bbox

        return new_geometry_collection
    else:
        new_geometry = new_geometry_collection['geometries'][0]
        if bbox:
            new_geometry['bbox'] = bbox

        return new_geometry


def union_by_split(geometry_list, split_factor=2):
    """
    Union geometry list with split list method (split_factor default 2 by 2)
    * OGR dependencie : Union *
    """

    len_list = len(geometry_list)
    if len_list > split_factor:
        union_geom_list = []
        for i in range(split_factor):
            # first iteration
            if i == 0:
                split_geometry_list = geometry_list[:int(len_list / split_factor)]
            # last iteration
            elif i == split_factor - 1:
                begin = int(len_list / split_factor) * i
                split_geometry_list = geometry_list[begin:]
            # others iterations
            else:
                begin = int(len_list / split_factor) * i
                end = (int(len_list / split_factor)) * (i + 1)
                split_geometry_list = geometry_list[begin:end]

            # adding union to geom list
            union_geom_list.append(union_by_split(split_geometry_list, split_factor))

        for i, union_geom in enumerate(union_geom_list):
            if i == 0:
                ogr_geom_unioned = geojson_to_ogr_geom(union_geom)
            else:
                temp_geom = geojson_to_ogr_geom(union_geom)
                ogr_geom_unioned = ogr_geom_unioned.Union(temp_geom)

        geojson_unioned = ogr_geom_to_geojson(ogr_geom_unioned)

        return geojson_unioned

    else:
        if len(geometry_list) > 1:

            for i, union_geom in enumerate(geometry_list):
                if i == 0:
                    ogr_geom_unioned = geojson_to_ogr_geom(union_geom)
                else:
                    temp_geom = geojson_to_ogr_geom(union_geom)
                    ogr_geom_unioned = ogr_geom_unioned.Union(temp_geom)

            geojson_unioned = ogr_geom_to_geojson(ogr_geom_unioned)

            return geojson_unioned

        else:
            return geometry_list[0]


def coordinates_to_segment(coordinates):
    """
    This function yield
    :param coordinates:
    :return:
    """

    for i, point in enumerate(coordinates_to_point(coordinates)):
        if i == 0:
            pass
        else:
            yield (save_point, point)
        save_point = point


def geometry_to_coordinates_list(geometry):
    """
    Return an iterator as a coordinate list from a given geometry.
    Each list is a part of geometry
    """

    def iterate_over_coordinates(coordinates):

        if isinstance(coordinates[0][0], (int, float)):
            yield coordinates
        elif isinstance(coordinates, (list, tuple)):
            for coordinate_list in coordinates:
                for deeper_coordinates_list in iterate_over_coordinates(coordinate_list):
                    yield deeper_coordinates_list
        else:
            print('error your geometry in input is not correct')

    geometry_collection = geometry_to_geometry_collection(geometry)
    for geometry in geometry_collection['geometries']:
        coordinates = geometry['coordinates']
        for coordinates_list in iterate_over_coordinates(coordinates):
            yield coordinates_list
