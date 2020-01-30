import geoformat


def test_create_grid_index():
    geolayer = {
        "metadata": {"geometry_ref": {"type": "Polygon"}, "name": "Feature_MultiPolygon_2"},
        "features": {
            0: {
                "geometry": {
                    "type": "Polygon",
                    "coordinates": [
                        ((3.78, 10.0), (-14.0, 1.52), (3.78, 6.5), (8.0, 3.0), (3.78, 10.0))
                    ],
                }
            },
            1: {
                "geometry": {
                    "type": "Polygon",
                    "coordinates": [((3.0, 3.0), (8.0, -2.0), (-3.0, -3.0), (3.0, 3.0))],
                }
            },
            2: {
                "geometry": {
                    "type": "Polygon",
                    "coordinates": [
                        ((-13.28, -5.0), (-9.0, -2.2), (-1.0, -8.0), (-13.28, -5.0))
                    ],
                }
            },
        },
    }


    grid_idx = geoformat.create_grid_index(geolayer, x_grid_origin=8, y_grid_origin=10)

    if 'metadata' in grid_idx:
        if 'type' in grid_idx['metadata']:
            if grid_idx['metadata']['type'] == 'grid':
                grid_value = True
            else:
                raise ValueError
        else:
            raise KeyError("'type' key is missing in grid index")

        if 'mesh_size' in grid_idx['metadata']:
            if round(grid_idx['metadata']['mesh_size'], 2) == 15.09:
                mesh_size_value = True
            else:
                raise ValueError
        else:
            raise KeyError("'mesh_size' key is missing in grid index")
        
        if 'x_grid_origin' in grid_idx['metadata']:
            if grid_idx['metadata']['x_grid_origin'] == 8:
                x_origin_value = True
            else:
                raise ValueError
        else:
            raise KeyError("'x_grid_origin' key is missing in grid index")
            
        if 'y_grid_origin' in grid_idx['metadata']:
            if grid_idx['metadata']['y_grid_origin'] == 10:
                y_origin_value = True
            else:
                raise ValueError
        else:
            raise KeyError("'y_grid_origin' key is missing in grid index")
            
    else:
        raise KeyError("'metadata' key is missing in grid index")
    
    if 'index' in grid_idx:
        if len(grid_idx['index']) == 9:
            nb_index_value = True
    else:
        raise KeyError("'index' key is missing in grid index")


    grid_geolayer = geoformat.grid_index_to_geolayer(grid_idx)
    if grid_geolayer:
        grid_geolayer_value = True
    else:
        grid_geolayer_value = False

    if grid_value and mesh_size_value and x_origin_value and y_origin_value and nb_index_value and grid_geolayer_value:
        return True
    else:
        return False


if __name__ == '__main__':
    print(test_create_grid_index())
