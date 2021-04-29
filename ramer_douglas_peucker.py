import geoformat
import pprint

def ramer_douglas_peucker(coordinate_list, tolerance):

    # get corrdinate_list extremity points
    point_start = coordinate_list[0]
    point_end = coordinate_list[-1]

    # create segment with extremity points
    segment = [point_start, point_end]

    # initialize coordinate variables
    distance_max_point_segment = 0
    index_max_point_segment = None
    coordinate_list_without_start_end_points = coordinate_list[1:-1]

    for i_point, point in enumerate(coordinate_list_without_start_end_points):
        distance_point_segment = geoformat.euclidean_distance_point_vs_segment(point, segment)
        if distance_point_segment > tolerance:
            if distance_point_segment > distance_max_point_segment:
                distance_max_point_segment = distance_point_segment
                index_max_point_segment = i_point

    if index_max_point_segment is None:
        coordinate_list_result = segment
    else:
        coordinate_list_start = [point_start] + coordinate_list_without_start_end_points[:index_max_point_segment+1]
        coordinate_list_end = coordinate_list_without_start_end_points[index_max_point_segment:] + [point_end]
        segment_start = ramer_douglas_peucker(coordinate_list=coordinate_list_start, tolerance=tolerance)
        segment_end = ramer_douglas_peucker(coordinate_list=coordinate_list_end, tolerance=tolerance)
        coordinate_list_result = segment_start[:-1] + segment_end

    return coordinate_list_result

if __name__ == '__main__':
    loire_2154_path = "data/geojson/loire_2154.geojson"
    loire_path = "data/geojson/loire.geojson"
    loire_simplify_path = "data/geojson/loire_simplify.geojson"
    loire_geolayer = geoformat.geojson_to_geolayer(path=loire_path, crs=4326)
    print(loire_geolayer['metadata']['geometry_ref']['crs'])
    loire_2154_geolayer = geoformat.reproject_geolayer(geolayer=loire_geolayer, out_crs=2154)
    geoformat.geolayer_to_geojson(geolayer=loire_2154_geolayer, path=loire_2154_path, overwrite=True)
    feature_simplify_list = []

    for i_feat, feature in loire_geolayer['features'].items():
        geometry = feature['geometry']
        geometry_2154 = geoformat.reproject_geometry(geometry, in_crs=4326, out_crs=2154)
        geometry_coordinate_list = geometry_2154['coordinates']
        geometry_coordinate_list_round = geoformat.format_coordinates(geometry_coordinate_list, precision=0, delete_duplicate_following_coordinates=True)
        simplify_coordinate_list = ramer_douglas_peucker(geometry_coordinate_list_round, 10000)
        geometry_simplify = {'type':'LineString', 'coordinates':simplify_coordinate_list}
        feature_simplify = {'attributes':{'name':'loire', 'id':i_feat}, 'geometry':geometry_simplify}
        feature_simplify_list.append(feature_simplify)

    geolayer_simplify = geoformat.feature_list_to_geolayer(feature_list=feature_simplify_list, geolayer_name='loire_simplify')
    pprint.pprint(geolayer_simplify)
    geoformat.geolayer_to_geojson(geolayer=geolayer_simplify, path=loire_simplify_path, overwrite=True)

