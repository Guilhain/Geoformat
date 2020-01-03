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


# merged_multi_linestring = geoformat.line_merge(multi_linestring_a)
# merged_multi_linestring = geoformat.line_merge(multi_linestring_b)
# merged_multi_linestring = geoformat.line_merge(multi_linestring_c)
merged_multi_linestring = geoformat.line_merge(multi_linestring_d)

print('input:', multi_linestring_d)
print('ouput:', merged_multi_linestring)# ring with 2 parts
