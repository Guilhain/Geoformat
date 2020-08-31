
from tests.test_all import test_function


from geoformat_lib.geoprocessing.split import (
    segment_split_by_point,
    linestring_split_by_point
)

from tests.data.segments import (
    segment_a,
    segment_g,
    segment_h
)

segment_split_by_point_parameters = {
    0: {
        "segment": segment_a,
        "point": [-5, -5],
        "tolerance": None,
        "return_value": ()
    },
    1: {
        "segment": segment_a,
        "point": [0, 0],
        "tolerance": None,
        "return_value": ()
    },
    2: {
        "segment": segment_a,
        "point": [0, 1],
        "tolerance": None,
        "return_value": ()
    },
    3: {
        "segment": segment_a,
        "point": [0, 0.5],
        "tolerance": None,
        "return_value": (([0, 0], [0, 0.5]), ([0, 0.5], [0, 1]))
    },
    4: {
        "segment": segment_h,
        "point": [-5, -5],
        "tolerance": None,
        "return_value": ()
    },
    5: {
        "segment": segment_h,
        "point": [-1, -1],
        "tolerance": None,
        "return_value": ()
    },
    6: {
        "segment": segment_h,
        "point": [-1, 1],
        "tolerance": None,
        "return_value": ()
    },
    7: {
        "segment": segment_h,
        "point": [-1, 0],
        "tolerance": None,
        "return_value": (([-1, -1], [-1, 0]), ([-1, 0], [-1, 1]))
    },
    8: {
        "segment": segment_g,
        "point": [-5, -5],
        "tolerance": None,
        "return_value": ()
    },
    9: {
        "segment": segment_g,
        "point": [1, -1],
        "tolerance": None,
        "return_value": ()
    },
    10: {
        "segment": segment_g,
        "point": [-1, 1],
        "tolerance": None,
        "return_value": ()
    },
    11: {
        "segment": segment_g,
        "point": [0, 0],
        "tolerance": None,
        "return_value": (([1, -1], [0, 0]), ([0, 0], [-1, 1]))
    },
    12: {
        "segment": segment_a,
        "point": [0.1, 0.5],
        "tolerance": 0.1,
        "return_value": (([0, 0], [0.1, 0.5]), ([0.1, 0.5], [0, 1]))
    },
    13: {
        "segment": segment_a,
        "point": [0.1, 0.45],
        "tolerance": 0.01,
        "return_value": ()
    },
    14: {
        "segment": segment_g,
        "point": [1, -0.9],
        "tolerance": 0.1,
        "return_value": ()
    },
    15: {
        "segment": segment_g,
        "point": [1, -0.9],
        "tolerance": 0.01,
        "return_value": ()
    },
    16: {
        "segment": segment_h,
        "point": [-1, 1.1],
        "tolerance": 0.1,
        "return_value": ()
    },
    17: {
        "segment": segment_h,
        "point": [-1, 1.1],
        "tolerance": 0.01,
        "return_value": ()
    },
}

linestring_split_by_point_parameters = {
    0: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {'type': 'Point', 'coordinates': [-10, -5]},  # point on segment
        "tolerance": None,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, -5]]},
                             {'type': 'LineString', 'coordinates': [[-10, -5], [-10, 10], [10, 10]]}
                         ]
                         }
    },
    1: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type": "MultiPoint", "coordinates": [[-10, -5], [-10, 2]]},  # point on segment
        "tolerance": None,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, -5]]},
                             {'type': 'LineString', 'coordinates': [[-10, -5], [-10, 2]]},
                             {'type': 'LineString', 'coordinates': [[-10, 2], [-10, 10], [10, 10]]}
                         ]
                         }
    },
    2: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type":  "MultiPoint", "coordinates": [[-10, -5], [-10, 2], [8, 10]]},  # point on segment
        "tolerance": None,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, -5]]},
                             {'type': 'LineString', 'coordinates': [[-10, -5], [-10, 2]]},
                             {'type': 'LineString', 'coordinates': [[-10, 2], [-10, 10], [8, 10]]},
                             {'type': 'LineString', 'coordinates': [[8, 10], [10, 10]]}
                         ]
                         }
    },
    3: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type": "Point", "coordinates": [-10, -10]},  # point on extremity of linestring segment
        "tolerance": None,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
                         ]
                         }
    },
    4: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type": "Point", "coordinates": [-10, 10]},  # point on extremity of linestring segment
        "tolerance": None,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10]]},
                             {'type': 'LineString', 'coordinates': [[-10, 10], [10, 10]]},
                         ]
                         }
    },
    5: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type": "Point", "coordinates": [10, 10]},  # point on extremity of linestring segment
        "tolerance": None,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
                         ]
                         }
    },
    6: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type": "MultiPoint", "coordinates": [[-10, -10], [-10, 10], [10, 10]]},  # point on extremity of
                                                                                            # linestring segment
        "tolerance": None,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10]]},
                             {'type': 'LineString', 'coordinates': [[-10, 10], [10, 10]]},
                         ]
                         }
    },
    7: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type": "MultiPoint", "coordinates": [[-10, -5], [-10, 10]]},
        "tolerance": None,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, -5]]},
                             {'type': 'LineString', 'coordinates': [[-10, -5], [-10, 10]]},
                             {'type': 'LineString', 'coordinates': [[-10, 10], [10, 10]]},
                         ]
                         }
    },
    8: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type": "MultiPoint", "coordinates": [[-10, -5], [-10, 10], [8, 10]]},
        "tolerance": None,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, -5]]},
                             {'type': 'LineString', 'coordinates': [[-10, -5], [-10, 10]]},
                             {'type': 'LineString', 'coordinates': [[-10, 10], [8, 10]]},
                             {'type': 'LineString', 'coordinates': [[8, 10], [10, 10]]},
                         ]
                         }
    },
    9: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type": "MultiPoint", "coordinates": [[8, 10], [-10, 10], [-10, -5]]},
        "tolerance": None,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, -5]]},
                             {'type': 'LineString', 'coordinates': [[-10, -5], [-10, 10]]},
                             {'type': 'LineString', 'coordinates': [[-10, 10], [8, 10]]},
                             {'type': 'LineString', 'coordinates': [[8, 10], [10, 10]]},
                         ]
                         }
    },
    10: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {'type': 'Point', 'coordinates': [-10, -5]},  # point on segment
        "tolerance": 1,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, -5]]},
                             {'type': 'LineString', 'coordinates': [[-10, -5], [-10, 10], [10, 10]]}
                         ]
                         }
    },
    11: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type": "MultiPoint", "coordinates": [[-10, -5], [-10, 2]]},  # point on segment
        "tolerance": 1,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, -5]]},
                             {'type': 'LineString', 'coordinates': [[-10, -5], [-10, 2]]},
                             {'type': 'LineString', 'coordinates': [[-10, 2], [-10, 10], [10, 10]]}
                         ]
                         }
    },
    12: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type":  "MultiPoint", "coordinates": [[-10, -5], [-10, 2], [8, 10]]},  # point on segment
        "tolerance": 1,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, -5]]},
                             {'type': 'LineString', 'coordinates': [[-10, -5], [-10, 2]]},
                             {'type': 'LineString', 'coordinates': [[-10, 2], [-10, 10], [8, 10]]},
                             {'type': 'LineString', 'coordinates': [[8, 10], [10, 10]]}
                         ]
                         }
    },
    13: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type": "Point", "coordinates": [-10, -10]},  # point on extremity of linestring segment
        "tolerance": 1,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
                         ]
                         }
    },
    14: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type": "Point", "coordinates": [-10, 10]},  # point on extremity of linestring segment
        "tolerance": 1,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10]]},
                             {'type': 'LineString', 'coordinates': [[-10, 10], [10, 10]]},
                         ]
                         }
    },
    15: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type": "Point", "coordinates": [10, 10]},  # point on extremity of linestring segment
        "tolerance": 1,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
                         ]
                         }
    },
    16: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type": "MultiPoint", "coordinates": [[-10, -10], [-10, 10], [10, 10]]},  # point on extremity of
                                                                                            # linestring segment
        "tolerance": 1,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10]]},
                             {'type': 'LineString', 'coordinates': [[-10, 10], [10, 10]]},
                         ]
                         }
    },
    17: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type": "MultiPoint", "coordinates": [[-10, -5], [-10, 10]]},
        "tolerance": 1,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, -5]]},
                             {'type': 'LineString', 'coordinates': [[-10, -5], [-10, 10]]},
                             {'type': 'LineString', 'coordinates': [[-10, 10], [10, 10]]},
                         ]
                         }
    },
    18: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type": "MultiPoint", "coordinates": [[-10, -5], [-10, 10], [8, 10]]},
        "tolerance": 1,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, -5]]},
                             {'type': 'LineString', 'coordinates': [[-10, -5], [-10, 10]]},
                             {'type': 'LineString', 'coordinates': [[-10, 10], [8, 10]]},
                             {'type': 'LineString', 'coordinates': [[8, 10], [10, 10]]},
                         ]
                         }
    },
    19: {
        "linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
        "point": {"type": "MultiPoint", "coordinates": [[8, 10], [-10, 10], [-10, -5]]},
        "tolerance": 1,
        "bbox": False,
        "return_value": {'type': 'GeometryCollection',
                         'geometries': [
                             {'type': 'LineString', 'coordinates': [[-10, -10], [-10, -5]]},
                             {'type': 'LineString', 'coordinates': [[-10, -5], [-10, 10]]},
                             {'type': 'LineString', 'coordinates': [[-10, 10], [8, 10]]},
                             {'type': 'LineString', 'coordinates': [[8, 10], [10, 10]]},
                         ]
                         }
    }
}

# segment_split_by_point
print(test_function(segment_split_by_point, segment_split_by_point_parameters))

# # linestring_split_by_point
# print(test_function(linestring_split_by_point, linestring_split_by_point_parameters))