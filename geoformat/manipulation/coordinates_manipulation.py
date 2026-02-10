def coordinates_dict(coordinates, path=None):

    coordinates_index_dict = {}

    if isinstance(coordinates[0], (float, int)):
        coordinates_index_dict[0,] = coordinates
    elif isinstance(coordinates[0], (list, tuple)):
        for i_coord, coord in enumerate(coordinates):
            coord_result = coordinates_dict(coordinates=coord, path=(i_coord,))
            for key in coord_result:
                idx = i_coord,
                if key == (0,) and len(coord_result) == 1:
                    new_idx = idx
                else:
                    new_idx = idx + key
                coordinates_index_dict[new_idx] = coord_result[key]
    else:
        raise Exception("Coordinates index must be either a list or a tuple")


    return coordinates_index_dict
