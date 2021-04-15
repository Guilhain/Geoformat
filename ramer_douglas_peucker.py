import geoformat

def ramer_douglas_peucker(coordinate_list, tolerance):
    print(coordinate_list)
    point_start = coordinate_list[0]
    point_end = coordinate_list[-1]
    segment = [point_start, point_end]
    print(segment)
    distance_max_point_segment = 0
    index_max_point_segment = None
    coordinate_list_without_start_end_points = coordinate_list[1:-1]

    for i_point, point in enumerate(coordinate_list_without_start_end_points):
        distance_point_segment = geoformat.euclidean_distance_point_vs_segment(point, segment)
        if distance_point_segment > distance_max_point_segment:
            distance_max_point_segment = distance_point_segment
            index_max_point_segment = i_point

    print(index_max_point_segment, distance_max_point_segment, coordinate_list_without_start_end_points[index_max_point_segment])
    coordinate_list_start = [point_start] + coordinate_list_without_start_end_points[:index_max_point_segment+1]
    coordinate_list_end = coordinate_list_without_start_end_points[index_max_point_segment:] + [point_end]
    print(coordinate_list_start[-1], len(coordinate_list_start))
    print(coordinate_list_end[0], len(coordinate_list_end))

if __name__ == '__main__':
    loire_path = "data/geojson/loire.geojson"
    loire_geolayer = geoformat.geojson_to_geolayer(loire_path)

    for i_feat, feature in loire_geolayer['features'].items():
        geometry = feature['geometry']
        geometry_2154 = geoformat.reproject_geometry(geometry, in_crs=4326, out_crs=2154)
        geometry_coordinate_list = geometry_2154['coordinates']
        geometry_coordinate_list_round = geoformat.format_coordinates(geometry_coordinate_list, precision=0, delete_duplicate_following_coordinates=True)
        ramer_douglas_peucker(geometry_coordinate_list_round, 10000)



