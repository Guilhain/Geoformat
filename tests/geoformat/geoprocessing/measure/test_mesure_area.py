from geoformat.geoprocessing.measure.mesure_area import (
    shoelace_formula,
    triangle_area
)

from tests.utils.tests_utils import test_function

shoelace_formula_parameters = {
    0: {
        "ring_coordinates": [[-1, 1], [1, 1], [1, -1], [-1, -1]],  # convex boundary
        "absolute_value": True,
        "return_value": 4.
    },
    1: {
        "ring_coordinates": [[-1, -1], [1, -1], [1, 1], [-1, 1]],  # reverse convex boundary
        "absolute_value": True,
        "return_value": 4.
    },
    2: {
        "ring_coordinates": [[-1, -1], [0, 0], [1, -1], [1, 1], [-1, 1]],  # concave boundary
        "absolute_value": True,
        "return_value": 3.
    },
    3: {
        "ring_coordinates": [[-1, 1], [1, 1], [1, -1], [0, 0], [-1, -1]],  # reverse concave boundary
        "absolute_value": True,
        "return_value": 3.
    },
    4: {
        "ring_coordinates": [[-1, 1], [1, 1], [1, -1], [-1, -1]],  # convex boundary
        "absolute_value": False,
        "return_value": 4.
    },
    5: {
        "ring_coordinates": [[-1, -1], [1, -1], [1, 1], [-1, 1]],  # reverse convex boundary
        "absolute_value": False,
        "return_value": -4.
    },
    6: {
        "ring_coordinates": [[-1, -1], [0, 0], [1, -1], [1, 1], [-1, 1]],  # concave boundary
        "absolute_value": False,
        "return_value": -3.
    },
    7: {
        "ring_coordinates": [[-1, 1], [1, 1], [1, -1], [0, 0], [-1, -1]],  # reverse concave boundary
        "absolute_value": False,
        "return_value": 3.
    },
    8: {
        "ring_coordinates":[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]],
        "absolute_value": False,
        "return_value": 4118.0379299999995
    },
    9: {
        "ring_coordinates": [[-237872.03, 5988382.54], [-209743.21, 5987159.55], [-198124.78, 5976152.62], [-237872.03, 5988382.54]],
        "absolute_value": False,
        "return_value": 147701364.50845337
    },
    10: {
        "ring_coordinates": [[-209743.21, 5987159.55], [-198124.78, 5976152.62], [-174276.42, 5974318.13], [-209743.21, 5987159.55]],
        "absolute_value": False,
        "return_value": -120591667.74203491
    },
    11: {
        "ring_coordinates": [[-198124.78, 5976152.62], [-174276.42, 5974318.13], [-154097.05, 5986548.06], [-198124.78, 5976152.62]],
        "absolute_value": False,
        "return_value": -164341312.94303894
    },
    12: {
        "ring_coordinates": [[-237872.03, 5988382.54], [-209743.21, 5987159.55], [-198124.78, 5976152.62], [-237872.03, 5988382.54]],
        "absolute_value": True,
        "return_value": 147701364.50845337
    },
    13: {
        "ring_coordinates": [[-209743.21, 5987159.55], [-198124.78, 5976152.62], [-174276.42, 5974318.13], [-209743.21, 5987159.55]],
        "absolute_value": True,
        "return_value": 120591667.74203491
    },
    14: {
        "ring_coordinates": [[-198124.78, 5976152.62], [-174276.42, 5974318.13], [-154097.05, 5986548.06], [-198124.78, 5976152.62]],
        "absolute_value": True,
        "return_value": 164341312.94303894
    },
}


triangle_area_parameters = {
    0: {
        "vertex_a": (0, 1),
        "vertex_b": (1, 0),
        "vertex_c": (0, 0),
        "return_value": 0.5
    },
    1: {
        "vertex_a": [1, 3.5],
        "vertex_b": [4, 0.5],
        "vertex_c": [5, 4.5],
        "return_value": 7.5
    },
    2: {
        "vertex_a": [4, 0.5],
        "vertex_b": [5, 4.5],
        "vertex_c": [1.5, 5],
        "return_value": 7.25
    },
    3: {
        "vertex_a": [-237872.03, 5988382.54],
        "vertex_b": [-209743.21, 5987159.55],
        "vertex_c": [-198124.78, 5976152.62],
        "return_value": 147701364.50844455
    },
    4: {
        "vertex_a": [-209743.21, 5987159.55],
        "vertex_b": [-198124.78, 5976152.62],
        "vertex_c": [-174276.42, 5974318.13],
        "return_value": 120591667.74204507
    },
    5: {
        "vertex_a": [-198124.78, 5976152.62],
        "vertex_b": [-174276.42, 5974318.13],
        "vertex_c": [-154097.05, 5986548.06],
        "return_value": 164341312.94304866
    },

}

def test_all():
    # shoelace_formula
    print(test_function(shoelace_formula, shoelace_formula_parameters))

    # triangle_area
    print(test_function(triangle_area, triangle_area_parameters))


if __name__ == '__main__':
    # import geoformat
    # geoformat.draw_geometry(geometry={"type": "Polygon", "coordinates": [[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]]})
    test_all()
