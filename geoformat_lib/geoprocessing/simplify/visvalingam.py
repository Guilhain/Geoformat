from geoformat_lib.geoprocessing.measure.area import triangle_area


# - récupère une liste de coordonnées(points) en mètres.
# - récupère une tolérance (superficie minimale à afficher).

# - calcule l'aire du triangle en partant du 1er point (points 1,2,3):
#   (hauteur X base) / 2.
# - change le point de départ (+1) et calcul l'aire du nouveau triangle.
# - stocke en mémoire tous les aires des triangles.
# - s'arrête de calculer les aires dès qu'il n'y a que deux points de disponible.

# - cherche la plus petite aire, supprime le deuxième point du triangle et le nombre de points restant.
# - même chose jusqu'à ce qu'il n'y ait plus rien à simplifier.

# TODO :
#  0\ changer le sens du signe
#  1\ pour des question de perf ajouter une variable a l'entrée de la function visvalingam permettant de transmettre l'air des triangle si on les a déjà calculé (question de perf)
#  2\ recalculer l'air du/des nouveaux triangles créer par la suppression d'une coordonnée
def recompute_idx_point_with_low_area(_coordinate_list, _idx, _coordinates_idx_with_low_area, _tolerance):
    """
    The aim of this function is to recompute, after a point deletion, triangular area for points after and before
    deleted point if it's possible.
    If area if lower than tolerance we add idx point in coordinates_idx_with_low_area to make deletion.

    :param _coordinate_list:
    :param _idx:
    :param _coordinates_idx_with_low_area:
    :param _tolerance:
    :return: updated coordinates_idx_with_low_area
    """

    # if there are anough coordinates to compute triangle after
    # AND we have not yet decide to delete point before
    if _idx > 1 and _idx - 1 not in _coordinates_idx_with_low_area:
        triangle_before_area = triangle_area(point_a=_coordinate_list[_idx - 2], point_b=_coordinate_list[_idx - 1],
                                             point_c=_coordinate_list[_idx])
        print('triangle_before_area', triangle_before_area)
        if triangle_before_area < _tolerance:
            # del coordinate_list[idx - 1]
            _coordinates_idx_with_low_area = _coordinates_idx_with_low_area + [_idx - 1]

    # if there are enough coordinates to compute triangle after
    if len(_coordinate_list) - 1 >= _idx + 1:
        triangle_after_area = triangle_area(point_a=_coordinate_list[_idx - 1], point_b=_coordinate_list[_idx],
                                            point_c=_coordinate_list[_idx + 1])
        print('triangle_after_area', triangle_after_area)
        if triangle_after_area < _tolerance:
            # del coordinate_list[idx]
            # coordinate_list = recurvise_deleting_points(coordinate_list, idx, coordinates_idx_with_low_area)
            _coordinates_idx_with_low_area = _coordinates_idx_with_low_area + [_idx]

    return _coordinates_idx_with_low_area


def visvalingam(coordinate_list, tolerance):
    """
    :param coordinate_list:
    :param tolerance:
    :return:
    """

    # if coordinates_list is not empty and have more than 2 coordinates
    if len(coordinate_list) > 2:

        coordinates_idx_with_low_area = []
        nb_coordinates = len(coordinate_list)
        for i_point, point in enumerate(coordinate_list):
            # get points to compute triangular area
            if i_point == 0:
                continue
            elif i_point == nb_coordinates - 1:
                break
            else:
                point_a = coordinate_list[i_point - 1]

            point_b = point
            point_c = coordinate_list[i_point + 1]
            # area calculation
            area = triangle_area(point_a, point_b, point_c)
            print('area', i_point, point, area, (point_a, point_b, point_c))
            if area < tolerance:
                coordinates_idx_with_low_area.append(i_point)

        print('point to delete', coordinates_idx_with_low_area)

        # if there is coordinates to delete
        if coordinates_idx_with_low_area:
            # we loop on list until there is coordinates inside
            while coordinates_idx_with_low_area:
                # get idx to coordinates and delete it from while coordinates_idx_with_low_area
                idx = coordinates_idx_with_low_area[-1]
                del coordinates_idx_with_low_area[-1]
                print('delete this point:', idx, coordinate_list[idx])
                # delete low area coordinates with idx
                del coordinate_list[idx]

                # now we have to recalculated area for triangle before and after deleting point (if it's possible)
                coordinates_idx_with_low_area = recompute_idx_point_with_low_area(
                    _coordinate_list=coordinate_list,
                    _idx=idx,
                    _coordinates_idx_with_low_area=coordinates_idx_with_low_area,
                    _tolerance=tolerance
                )

                # recompute_start_idx = idx-2
                # recompute_end_idx = idx+2
                # print('\t', recompute_start_idx, recompute_end_idx)
                # # TODO
                # #  - do not add point that will be deleted in recompute_area_after_delete_coordinates
                # #  - do not recalculate area for triangle after if point delete is second to last
                # #  - do not recalculate area for triangle before if point to deleted is at second position to coordinate_list
                # recompute_area_after_delete_coordinates = coordinate_list[recompute_start_idx:recompute_end_idx]
                # print('\trecompute coord', recompute_area_after_delete_coordinates) # between 1 and 4 points
                # if len(recompute_area_after_delete_coordinates) >= 3:
                #     recomputed_area = visvalingam(recompute_area_after_delete_coordinates, tolerance)
                #     if len(recomputed_area) != recompute_area_after_delete_coordinates:
                #         coordinate_list = coordinate_list[:recompute_start_idx] + recomputed_area + coordinate_list[recompute_end_idx:]
                #         print('new coordinate_list:', coordinate_list)

        #         if area > triangle_area_max_point:
        #             triangle_area_max_point = area
        #             index_max_point = i_point
        #
        # if index_max_point is None:
        #     coordinate_list_result = segment
        # else:
        #     coordinate_list_start = [point_start] + coordinate_list_without_start_end_points[:index_max_point+1]
        #     coordinate_list_end = coordinate_list_without_start_end_points[index_max_point:] + [point_end]
        #     segment_start = visvalingam(coordinate_list=coordinate_list_start, tolerance=tolerance)
        #     segment_end = visvalingam(coordinate_list=coordinate_list_end, tolerance=tolerance)
        #     coordinate_list_result = segment_start[:-1] + segment_end

    return coordinate_list
