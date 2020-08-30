
from tests.test_all import test_function


from geoformat_lib.geoprocessing.split import (
    segment_split_by_point,
    linestring_split_by_point
)

from tests.data.segments import (
    segment_a,
    segment_h
)

segment_split_by_point_parameters = {
    0: {
        "segment": segment_a,
        "point": [-5, -5],
        "return_value": ()
    },
    1: {
        "segment": segment_a,
        "point": [0, 0],
        "return_value": (segment_a,)
    },
    2: {
        "segment": segment_a,
        "point": [0, 1],
        "return_value": (segment_a,)
    },
    3: {
        "segment": segment_a,
        "point": [0.5, 0.5],
        "return_value": ([[0, 0], [0.5, 0.5]], [[0.5, 0.5], [0, 1]])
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

# linestring_split_by_point
print(test_function(linestring_split_by_point, linestring_split_by_point_parameters))