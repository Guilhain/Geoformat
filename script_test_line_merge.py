import geoformat

# basique multilinestring
multi_linestring_a = {"type": "MultiLineString",
                    "coordinates": [
                                    [[2, 8], [4, 6]],
                                    [[4, 2], [7, 6]],
                                    [[4, 2], [4, 6]],
                                    [[2, 8], [1, 4]],
                                    [[6, 0], [4, 2]],
                                    [[10, 3], [7, 6]],
                                    [[5, 10], [7, 8]],
                                    [[7, 8], [9, 10]]
                    ]
                      }
# ring with 4 parts
multi_linestring_b = {"type": "MultiLineString",
                      "coordinates": [
                                        [[2, 3], [5, 2], [8, 4]],
                                        [[5, 9], [3, 6]],
                                        [[3, 6], [2, 3]],
                                        [[8, 4], [9, 7], [5, 9]],

                      ]
                      }

# ring with 2 parts
multi_linestring_c = {"type": "MultiLineString",
                      "coordinates": [
                                        [[3, 6], [2, 3], [5, 2], [8, 4]],
                                        [[8, 4], [9, 7], [5, 9], [3, 6]],
                      ]
                      }
# ring with 2 parts but cancelled by a third part
multi_linestring_d = {"type": "MultiLineString",
                      "coordinates": [
                                        [[3, 6], [2, 3], [5, 2], [8, 4]],
                                        [[8, 4], [9, 7], [5, 9], [3, 6]],
                                        [[5, 2], [0, 0]]
                      ]
                      }

# ring with 2 parts but cancelled by a third part
multi_linestring_e = {"type": "MultiLineString",
                      "coordinates": [
                                        [[3, 6], [2, 3], [5, 2], [8, 4]],
                                        [[8, 4], [9, 7], [5, 9], [3, 6]],
                                        [[5, 2], [0, 0]],
                                        [[3, 6], [2, 3], [5, 2], [8, 4]],  # doublonned
                                        [[8, 4], [9, 7], [5, 9], [3, 6]],  # doublonned
                                        [[5, 2], [0, 0]]                   # doubloned
                      ]
                      }


# merged_multi_linestring = geoformat.line_merge(multi_linestring_a)
# merged_multi_linestring = geoformat.line_merge(multi_linestring_b)
# merged_multi_linestring = geoformat.line_merge(multi_linestring_c)
# merged_multi_linestring = geoformat.line_merge(multi_linestring_d)
# merged_multi_linestring = geoformat.line_merge(multi_linestring_e)

# print('input:', multi_linestring_e)
# print('ouput:', merged_multi_linestring)# ring with 2 parts


# now we loop on true geometries and test it
path = '/home/guilhain/PycharmProjects/tc_data_processes/src/tools/algo_collision/data/tc_lines.geojson'
path = '/home/guilhain/PycharmProjects/MAP_1635_2049/data/input/tc_lines_14.geojson'
geolayer = geoformat.ogr_layer_to_geolayer(path)

for i_feat in geolayer['features']:
    feature = geolayer['features'][i_feat]
    feature_geometry = feature['geometry']
    merged_geometry = geoformat.line_merge(feature_geometry)
    print(merged_geometry)
