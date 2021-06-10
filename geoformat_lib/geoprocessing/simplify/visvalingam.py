from geoformat_lib.geoprocessing.measure.area import triangle_area

# - récupère une liste de coordonnées(points) en mètres.
# - récupère un pourcentage de simplification (100% = aucune simplification / 0% = une ligne).

# - calcul le nombre de point qu'il devra rester sur le total:
#   seuil = nombre_de_points_de_base - (nombre_de_points_de_base X pourcentage / 100).

# - calcule l'aire du triangle en partant du 1er point (points 1,2,3):
#   (hauteur X base) / 2.
# - change le point de départ (+1) et calcul l'aire du nouveau triangle.
# - stocke en mémoire tous les aires des triangles.
# - s'arrête de calculer les aires dès qu'il n'y a que deux points de disponible.

# - cherche la plus petite aire, supprime le deuxième point du triangle et le nombre de points restant.
# - même chose jusqu'à ce que le seuil soit atteint.


def visvalingam(coordinate_list, tolerance):
    """
    :param coordinate_list:
    :param tolerance:
    :return:
    """

    # if coordinates_list is not empty and have more than 2 coordinates
    if len(coordinate_list) > 2:

        # get coordinates_list extremity points
        point_start = coordinate_list[0]
        point_end = coordinate_list[-1]

        # create segment with extremity points
        segment = [point_start, point_end]

        # initialize coordinate variables
        point_a = coordinate_list[0]
        point_c = coordinate_list[2]
        triangle_area_max_point = 0
        index_max_point = None
        coordinate_list_without_start_end_points = coordinate_list[1:-1]

        for i_point, point in enumerate(coordinate_list_without_start_end_points):
            point_b = point
            area = triangle_area(point_a, point_b, point_c)
            point_a = point_b
            point_c = coordinate_list_without_start_end_points[i_point+1]
            if area > tolerance:
                if area > triangle_area_max_point:
                    triangle_area_max_point = area
                    index_max_point = i_point

        if index_max_point is None:
            coordinate_list_result = segment
        else:
            coordinate_list_start = [point_a] + coordinate_list_without_start_end_points[:index_max_point+1]
            coordinate_list_end = coordinate_list_without_start_end_points[index_max_point:] + [point_c]
            segment_start = visvalingam(coordinate_list=coordinate_list_start, tolerance=tolerance)
            segment_end = visvalingam(coordinate_list=coordinate_list_end, tolerance=tolerance)
            coordinate_list_result = segment_start[:-1] + segment_end

    else:
        coordinate_list_result = coordinate_list

    return coordinate_list_result


