import geoformat

multi_linestring = {"type": "MultiLineString",
                    "coordinates": [[[2, 8], [4, 6]], [[4, 2], [7, 6]], [[4, 2], [4, 6]], [[2, 8], [1, 4]],
                                    [[6, 0], [4, 2]], [[10, 3], [7, 6]], [[5, 10], [7, 8]], [[7, 8], [9, 10]]]}

geoformat.line_merge(multi_linestring)