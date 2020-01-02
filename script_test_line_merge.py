import geoformat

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

multi_linestring_b = {"type": "MultiLineString",
                      "coordinates": [
                                        [[2, 3], [5, 2], [8, 4]],
                                        [[5, 9], [3, 6]],
                                        [[3, 6], [2, 3]],
                                        [[8, 4], [9, 7], [5, 9]],

                      ]
                      }

#merged_multi_linestring = geoformat.line_merge(multi_linestring_a)
merged_multi_linestring = geoformat.line_merge(multi_linestring_b)

print(multi_linestring_b)
print(merged_multi_linestring)