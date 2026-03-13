from tests.utils.tests_utils import test_function

from geoformat.geoprocessing.snap_to_grid import snap_vertex, snap_coordinates, snap_to_grid

from tests.data.geometries import (
    LINESTRING_loire_3857,
    MULTIPOLYGON_france_japan_3857,
    GEOMETRYCOLLECTION_paris_tokyo_loire_katsuragawa_river_france_japan_3857,
    GEOMETRYCOLLECTION_paris_tokyo_loire_katsuragawa_river_france_japan,
    POINT_paris,
    LINESTRING_loire,
    POLYGON_france,
    MULTIPOLYGON_france_with_corse_and_berre,
)


from tests.data.coordinates import (
    square_polygon_coordinates,
    polygon_square_with_holes_coordinates,
    square_polygon_with_collinear_and_duplicate_vertex_coordinates,
    multipoint_coordinates,
    multilinestring_coordinates,
    multipolygon_coordinates,
    france_with_corse_and_berre_4326_coordinates,
    france_with_lake_berre_as_hole_4326_coordinates,

)

snap_vertex_parameters = {
    0: {
        "vertex": [257439.91, 6077049.5],
        "size": 1,
        "return_value": [257440.0, 6077049.0]
    },
    1: {
        "vertex": [257439.91, 6077049.5],
        "size": 10,
        "return_value":  [257440.0, 6077050.0],
    },
    2: {
        "vertex": [257439.91, 6077049.5],
        "size": 0.5,
        "return_value": [257440.0, 6077049.5],
    },
    3: {
        "vertex": [257439.91, 6077049.5],
        "size": 0.01,
        "return_value": [257439.91, 6077049.5]
    },
    4: {
        "vertex": [15495314.37, 4163066.31],
        "size": 14569.597985,
        "return_value":[15502052.25604, 4166905.0237100003]
    },
}

snap_coordinates_parameters = {
    0: {
        "geometry_type": "Point",
        "coordinates": [257439.91, 6077049.5],
        "size": 1,
        "delete_collinear_vertex": False,
        "return_value": [257440.0, 6077049.0],
    },
    1: {
        "geometry_type": "Point",
        "coordinates": [257439.91, 6077049.5],
        "size": 10,
        "delete_collinear_vertex": False,
        "return_value": [257440.0, 6077050.0],
    },
    2: {
        "geometry_type": "Point",
        "coordinates": [257439.91, 6077049.5],
        "size": 0.5,
        "delete_collinear_vertex": False,
        "return_value": [257440.0, 6077049.5],
    },
    3: {
        "geometry_type": "Point",
        "coordinates": [257439.91, 6077049.5],
        "size": 0.01,
        "delete_collinear_vertex": False,
        "return_value": [257439.91, 6077049.5],
    },
    4: {
        "geometry_type": "LineString",
        "coordinates": [[1, 0], [2.1, 0.9], [3, 2], [3.1, 2.25], [3.9, 3.1], [5, 4]],
        "size": 1,
        "delete_collinear_vertex": False,
        "return_value": [[1.0, 0.0], [2.0, 1.0], [3.0, 2.0], [4.0, 3.0], [5.0, 4.0]],
    },
    5: {
        "geometry_type": "LineString",
        "coordinates": [[1, 0], [2.1, 0.9], [3, 2], [3.1, 2.25], [3.9, 3.1], [5, 4]],
        "size": 1,
        "delete_collinear_vertex": True,
        "return_value": [[1, 0], [5, 4]],
    },
    6: {
        "geometry_type": "LineString",
        "coordinates": [[1, 0], [1, 1]],
        "size": 1,
        "delete_collinear_vertex": True,
        "return_value": [[1, 0], [1, 1]],
    },
    7: {
        "geometry_type": None,
        "coordinates": [[1, 0], [1, 1]],
        "size": 2,
        "delete_collinear_vertex": False,
        "return_value": [[2.0, 0.0]],
    },
    97: {
        "geometry_type": "LineString",
        "coordinates": [[1, 0], [1, 1]],
        "size": 2,
        "delete_collinear_vertex": False,
        "return_value": [],
    },
    8: {
        "geometry_type": "Polygon",
        "coordinates": square_polygon_coordinates,
        "size": 1,
        "delete_collinear_vertex": False,
        "return_value": square_polygon_coordinates,
    },
    9: {
        "geometry_type": "Polygon",
        "coordinates": square_polygon_coordinates,
        "size": 0.1,
        "delete_collinear_vertex": False,
        "return_value": square_polygon_coordinates,
    },
    10: {
        "geometry_type": None,
        "coordinates": square_polygon_coordinates,
        "size": 10,
        "delete_collinear_vertex": False,
        "return_value": [[[0.0, 0.0]]],
    },
    910: {
        "geometry_type": "Polygon",
        "coordinates": square_polygon_coordinates,
        "size": 10,
        "delete_collinear_vertex": False,
        "return_value": [],
    },
    11: {
        "geometry_type": None,
        "coordinates": square_polygon_coordinates,
        "size": 10,
        "delete_collinear_vertex": True,
        "return_value": [[[0.0, 0.0]]],
    },
    911: {
        "geometry_type": "Polygon",
        "coordinates": square_polygon_coordinates,
        "size": 10,
        "delete_collinear_vertex": True,
        "return_value": [],
    },
    12: {
        "geometry_type": "Polygon",
        "coordinates": polygon_square_with_holes_coordinates,
        "size": 0.1,
        "delete_collinear_vertex": False,
        "return_value": polygon_square_with_holes_coordinates,
    },
    13: {
        "geometry_type": None,
        "coordinates": polygon_square_with_holes_coordinates,
        "size": 1,
        "delete_collinear_vertex": False,
        "return_value":  [[[0.0, 0.0], [0.0, 1.0], [1.0, 1.0], [1.0, 0.0], [0.0, 0.0]], [[0.0, 1.0]], [[1.0, 0.0]], [[1.0, 1.0]], [[0.0, 0.0]]],
    },
    913: {
        "geometry_type": "Polygon",
        "coordinates": polygon_square_with_holes_coordinates,
        "size": 1,
        "delete_collinear_vertex": False,
        "return_value":  [[[0.0, 0.0], [0.0, 1.0], [1.0, 1.0], [1.0, 0.0], [0.0, 0.0]]],
    },
    14: {
        "geometry_type": None,
        "coordinates": polygon_square_with_holes_coordinates,
        "size": 10,
        "delete_collinear_vertex": False,
        "return_value": [[[0.0, 0.0]]],
    },
    914: {
        "geometry_type": "Polygon",
        "coordinates": polygon_square_with_holes_coordinates,
        "size": 10,
        "delete_collinear_vertex": False,
        "return_value": [],
    },
    15: {
        "geometry_type": None,
        "coordinates": polygon_square_with_holes_coordinates,
        "size": 10,
        "delete_collinear_vertex": True,
        "return_value": [[[0.0, 0.0]]],
    },
    915: {
        "geometry_type": "Polygon",
        "coordinates": polygon_square_with_holes_coordinates,
        "size": 10,
        "delete_collinear_vertex": True,
        "return_value": [],
    },
    16: {
        "geometry_type": "Polygon",
        "coordinates": square_polygon_with_collinear_and_duplicate_vertex_coordinates,
        "size": 0.1,
        "delete_collinear_vertex": False,
        "return_value": [[[0.0, 0.0], [0.0, 0.5], [0.0, 1.0], [0.5, 1.0], [1.0, 1.0], [1.0, 0.5], [1.0, 0.0], [0.5, 0.0], [0.0, 0.0]]],
    },
    17: {
        "geometry_type": "Polygon",
        "coordinates": square_polygon_with_collinear_and_duplicate_vertex_coordinates,
        "size": 1,
        "delete_collinear_vertex": False,
        "return_value": [[[0.0, 0.0], [0.0, 1.0], [1.0, 1.0], [1.0, 0.0], [0.0, 0.0]]],
    },
    18: {
        "geometry_type": "Polygon",
        "coordinates": square_polygon_with_collinear_and_duplicate_vertex_coordinates,
        "size": 0.1,
        "delete_collinear_vertex": True,
        "return_value": square_polygon_coordinates,
    },
    19: {
        "geometry_type": "Polygon",
        "coordinates": square_polygon_with_collinear_and_duplicate_vertex_coordinates,
        "size": 1,
        "delete_collinear_vertex": True,
        "return_value": square_polygon_coordinates,
    },
    20: {
        "geometry_type": None,
        "coordinates": square_polygon_with_collinear_and_duplicate_vertex_coordinates,
        "size": 10,
        "delete_collinear_vertex": True,
        "return_value": [[[0.0, 0.0]]],
    },
    920: {
        "geometry_type": "Polygon",
        "coordinates": square_polygon_with_collinear_and_duplicate_vertex_coordinates,
        "size": 10,
        "delete_collinear_vertex": True,
        "return_value": [],
    },
    21: {
        "geometry_type": None,
        "coordinates": square_polygon_with_collinear_and_duplicate_vertex_coordinates,
        "size": 10,
        "delete_collinear_vertex": True,
        "return_value": [[[0.0, 0.0]]],
    },
    921: {
        "geometry_type": "Polygon",
        "coordinates": square_polygon_with_collinear_and_duplicate_vertex_coordinates,
        "size": 10,
        "delete_collinear_vertex": True,
        "return_value": [],
    },
    22: {
        "geometry_type": "MultiPoint",
        "coordinates": multipoint_coordinates,
        "size": 0.01,
        "delete_collinear_vertex": False,
        "return_value": multipoint_coordinates,
    },
    23: {
        "geometry_type": "MultiPoint",
        "coordinates": multipoint_coordinates,
        "size": 10,
        "delete_collinear_vertex": False,
        "return_value": [[-160.0, 20.0]],
    },
    24: {
        "geometry_type": "MultiLineString",
        "coordinates": multilinestring_coordinates,
        "size": 0.01,
        "delete_collinear_vertex": False,
        "return_value": multilinestring_coordinates,
    },
    25: {
        "geometry_type": "MultiLineString",
        "coordinates": multilinestring_coordinates,
        "size": 10,
        "delete_collinear_vertex": False,
        "return_value":  [[[0.0, 10.0], [-130.0, 0.0]], [[20.0, -30.0], [0.0, 0.0], [0.0, 80.0]]],
    },
    26: {
        "geometry_type": "MultiLineString",
        "coordinates": multilinestring_coordinates,
        "size": 0.01,
        "delete_collinear_vertex": False,
        "return_value": multilinestring_coordinates,
    },
    27: {
        "geometry_type": "MultiLineString",
        "coordinates": multilinestring_coordinates,
        "size": 10,
        "delete_collinear_vertex": False,
        "return_value":  [[[0.0, 10.0], [-130.0, 0.0]], [[20.0, -30.0], [0.0, 0.0], [0.0, 80.0]]],
    },
    28: {
        "geometry_type": "MultiLineString",
        "coordinates": multilinestring_coordinates,
        "size": 0.01,
        "delete_collinear_vertex": False,
        "return_value": multilinestring_coordinates,
    },
    29: {
        "geometry_type": "MultiLineString",
        "coordinates": multilinestring_coordinates,
        "size": 10,
        "delete_collinear_vertex": False,
        "return_value":  [[[0.0, 10.0], [-130.0, 0.0]], [[20.0, -30.0], [0.0, 0.0], [0.0, 80.0]]],
    },
    30: {
        "geometry_type": "MultiLineString",
        "coordinates": multilinestring_coordinates,
        "size": 0.01,
        "delete_collinear_vertex": False,
        "return_value": multilinestring_coordinates,
    },
    31: {
        "geometry_type": "MultiLineString",
        "coordinates": multilinestring_coordinates,
        "size": 10,
        "delete_collinear_vertex": False,
        "return_value":  [[[0.0, 10.0], [-130.0, 0.0]], [[20.0, -30.0], [0.0, 0.0], [0.0, 80.0]]],
    },
    32: {
        "geometry_type": "MultiPolygon",
        "coordinates": multipolygon_coordinates,
        "size": 0.001,
        "delete_collinear_vertex": False,
        "return_value": multipolygon_coordinates,
    },
    33: {
        "geometry_type": "MultiPolygon",
        "coordinates": multipolygon_coordinates,
        "size": 1,
        "delete_collinear_vertex": False,
        "return_value": [[[[4.0, 9.0], [-131.0, 2.0], [35.0, 72.0], [4.0, 9.0]]], [[[23.0, -34.0], [-1.0, -5.0], [3.0, 78.0], [23.0, -34.0]]]],
    },
    34: {
        "geometry_type": "MultiPolygon",
        "coordinates": multipolygon_coordinates,
        "size": 10,
        "delete_collinear_vertex": False,
        "return_value": [[[[0.0, 10.0], [-130.0, 0.0], [40.0, 70.0], [0.0, 10.0]]], [[[20.0, -30.0], [0.0, 0.0], [0.0, 80.0], [20.0, -30.0]]]],
    },
    935: {
        "geometry_type": None,
        "coordinates": france_with_lake_berre_as_hole_4326_coordinates,
        "size": 10,
        "delete_collinear_vertex": True,
        "return_value": [[[0.0, 50.0], [0.0, 40.0], [10.0, 40.0], [10.0, 50.0], [0.0, 50.0]], [[10.0, 40.0]]],
    },
    35: {
        "geometry_type": "Polygon",
        "coordinates": france_with_lake_berre_as_hole_4326_coordinates,
        "size": 10,
        "delete_collinear_vertex": True,
        "return_value": [[[0.0, 50.0], [0.0, 40.0], [10.0, 40.0], [10.0, 50.0], [0.0, 50.0]]],
    },
    36: {
        "geometry_type": None,
        "coordinates": france_with_corse_and_berre_4326_coordinates,
        "size": 10,
        "delete_collinear_vertex": True,
        "return_value": [[[[0.0, 50.0], [0.0, 40.0], [10.0, 40.0], [10.0, 50.0], [0.0, 50.0]], [[10.0, 40.0]]], [[[10.0, 40.0]]]],
    },
    37: {
        "geometry_type": "MultiPolygon",
        "coordinates": france_with_corse_and_berre_4326_coordinates,
        "size": 10,
        "delete_collinear_vertex": True,
        "return_value": [[[[0.0, 50.0], [0.0, 40.0], [10.0, 40.0], [10.0, 50.0], [0.0, 50.0]]]],
    },
}

snap_to_grid_parameters = {
    0: {
        "geometry": {"type": "Point", "coordinates": [257439.91, 6077049.5]},
        "size": 1,
        "return_value": {"type": "Point", "coordinates": [257440.0, 6077049.0]},
    },
    1: {
        "geometry": {"type": "Point", "coordinates": [257439.91, 6077049.5]},
        "size": 10,
        "return_value": {"type": "Point", "coordinates": [257440.0, 6077050.0]},
    },
    2: {
        "geometry": {"type": "Point", "coordinates": [257439.91, 6077049.5]},
        "size": 0.5,
        "return_value": {"type": "Point", "coordinates": [257440.0, 6077049.5]},
    },
    3: {
        "geometry": {"type": "Point", "coordinates": [257439.91, 6077049.5]},
        "size": 0.01,
        "return_value": {"type": "Point", "coordinates": [257439.91, 6077049.5]},
    },
    4: {
        "geometry": {"type": "LineString", "coordinates": [[1, 0], [2.1, 0.9], [3, 2], [3.1, 2.25], [3.9, 3.1], [5, 4]]},
        "size": 1,
        "delete_collinear_vertex": False,
        "return_value": {"type": "LineString", "coordinates": [[1.0, 0.0], [2.0, 1.0], [3.0, 2.0], [4.0, 3.0], [5.0, 4.0]]},
    },
    5: {
        "geometry": {"type": "LineString",
                     "coordinates": [[1, 0], [2.1, 0.9], [3, 2], [3.1, 2.25], [3.9, 3.1], [5, 4]]},
        "size": 1,
        "delete_collinear_vertex": True,
        "return_value": {"type": "LineString", "coordinates": [[1, 0], [5, 4]]},
    },
    6: {
        "geometry": LINESTRING_loire_3857,
        "size":10,
        "return_value":{"type":"LineString","coordinates":[[-237870,5988380],[-209740,5987160],[-198120,5976150],[-174280,5974320],[-154100,5986550],[-145540,5998780],[-119240,6002450],[-104570,6003670],[-88060,6004280],[-78270,6004280],[-66650,6009170],[-52590,6009170],[-37300,6009170],[-32410,6008560],[-23240,5996330],[-4890,5983490],[9170,5977990],[18340,5980430],[48920,5996940],[67260,6001220],[91720,6009780],[116180,6010400],[149210,6032410],[155320,6045860],[181000,6060540],[182230,6071550],[194460,6079500],[204850,6083780],[218920,6089890],[245210,6084390],[257440,6077050],[295350,6051980],[307580,6038530],[328980,6018960],[317370,5998170],[342440,5969430],[344880,5941300],[389520,5912560],[409700,5892380],[412760,5881980],[426820,5861800],[447620,5848960],[451280,5812270],[452510,5782920],[448840,5766410],[457400,5755400],[469020,5738280],[465350,5710150],[473300,5695480],[468410,5678970],[461070,5656950],[448840,5654810],[437070,5651750],[436610,5643500],[435390,5636770],[440580,5624700],[434470,5621940],[435540,5617820],[437830,5613230],[435230,5604820]]}
    },
    7: {
        "geometry": LINESTRING_loire_3857,
        "size":1,
        "return_value": {'type': 'LineString', 'coordinates': [[-237872.0, 5988383.0], [-209743.0, 5987160.0], [-198125.0, 5976153.0], [-174276.0, 5974318.0], [-154097.0, 5986548.0], [-145536.0, 5998778.0], [-119242.0, 6002447.0], [-104566.0, 6003670.0], [-88055.0, 6004281.0], [-78272.0, 6004281.0], [-66653.0, 6009173.0], [-52589.0, 6009173.0], [-37301.0, 6009173.0], [-32409.0, 6008562.0], [-23237.0, 5996332.0], [-4892.0, 5983491.0], [9172.0, 5977987.0], [18345.0, 5980433.0], [48920.0, 5996943.0], [67265.0, 6001224.0], [91724.0, 6009785.0], [116184.0, 6010396.0], [149205.0, 6032410.0], [155320.0, 6045863.0], [181003.0, 6060539.0], [182226.0, 6071546.0], [194456.0, 6079495.0], [204851.0, 6083776.0], [218916.0, 6089891.0], [245210.0, 6084387.0], [257440.0, 6077049.0], [295353.0, 6051978.0], [307583.0, 6038525.0], [328985.0, 6018957.0], [317367.0, 5998166.0], [342438.0, 5969426.0], [344884.0, 5941297.0], [389523.0, 5912557.0], [409702.0, 5892378.0], [412760.0, 5881982.0], [426824.0, 5861803.0], [447615.0, 5848961.0], [451284.0, 5812272.0], [452507.0, 5782920.0], [448838.0, 5766409.0], [457399.0, 5755402.0], [469018.0, 5738281.0], [465349.0, 5710152.0], [473298.0, 5695476.0], [468406.0, 5678965.0], [461068.0, 5656952.0], [448838.0, 5654811.0], [437067.0, 5651754.0], [436608.0, 5643499.0], [435385.0, 5636772.0], [440583.0, 5624695.0], [434468.0, 5621943.0], [435538.0, 5617816.0], [437831.0, 5613230.0], [435232.0, 5604822.0]]},
    },
    8: {
        "geometry": MULTIPOLYGON_france_japan_3857,
        "size":14569.597985,
        "return_value": {'type': 'MultiPolygon', 'coordinates': [[[[276822.361715, 6643736.68116], [189404.773805, 6600027.887205], [189404.773805, 6468901.50534], [43708.793955, 6410623.1134], [0.0, 6366914.319445], [43708.793955, 6337775.123475], [-116556.78388, 6308635.927505], [-145695.97985, 6396053.515415], [-203974.37179, 6396053.515415], [-174835.17582, 6308635.927505], [-145695.97985, 6206648.74161], [-291391.9597, 6177509.54564], [-335100.753655, 6235787.93758], [-509935.929475, 6221218.339595], [-524505.52746, 6162939.947655], [-495366.33149, 6162939.947655], [-466227.13552, 6133800.751685], [-509935.929475, 6119231.1537], [-480796.733505, 6060952.76176], [-451657.537535, 6104661.555715], [-305961.557685, 6060952.76176], [-218543.969775, 5958965.575865], [-247683.165745, 5929826.379895], [-131126.381865, 5827839.194], [-116556.78388, 5740421.60609], [-72847.989925, 5638434.420195], [-131126.381865, 5696712.812135], [-131126.381865, 5521877.636315], [-189404.773805, 5361612.05848], [58278.39194, 5259624.872585], [72847.989925, 5288764.068555], [203974.37179, 5230485.676615], [364239.949625, 5215916.07863], [320531.15567, 5303333.66654], [466227.13552, 5390751.25445], [553644.72343, 5390751.25445], [670201.50731, 5332472.86251], [713910.301265, 5347042.460495], [845036.68313, 5419890.45042], [845036.68313, 5478168.84236], [786758.29119, 5492738.440345], [743049.497235, 5623864.82221], [772188.693205, 5725852.008105], [772188.693205, 5842408.791985], [684771.105295, 5784130.400045], [684771.105295, 5856978.38997], [757619.09522, 5944395.97788], [845036.68313, 6031813.56579], [845036.68313, 6119231.1537], [917884.673055, 6264927.13355], [743049.497235, 6294066.32952], [713910.301265, 6352344.72146], [641062.31134, 6337775.123475], [509935.929475, 6454331.907355], [320531.15567, 6556319.09325], [276822.361715, 6643736.68116]]], [[[15676887.43186, 5084789.696765], [15574900.245965, 4968232.912885], [15589469.84395, 4793397.737065], [15545761.049995, 4662271.3552], [15458343.462085, 4545714.57132], [15283508.286265, 4400018.59147], [15239799.49231, 4443727.385425], [15298077.88425, 4502005.777365], [15210660.29634, 4487436.17938], [15225229.894325, 4414588.189455], [15123242.70843, 4298031.405575], [15137812.306415, 4254322.61162], [15079533.914475, 4225183.41565], [15050394.718505, 4283461.80759], [14860989.9447, 4225183.41565], [14831850.74873, 4239753.013635], [14759002.758805, 4225183.41565], [14773572.35679, 4196044.21968], [14627876.37694, 4094057.033785], [14569597.985, 4079487.4358], [14584167.582985, 4021209.04386], [14657015.57291, 4035778.641845], [14729863.562835, 4006639.445875], [14729863.562835, 4079487.4358], [14773572.35679, 4064917.837815], [14846420.346715, 4094057.033785], [14904698.738655, 4079487.4358], [14962977.130595, 4137765.82774], [15021255.522535, 4123196.229755], [15064964.31649, 4137765.82774], [15050394.718505, 4079487.4358], [15094103.51246, 3948361.053935], [15181521.10037, 4050348.23983], [15239799.49231, 4094057.033785], [15210660.29634, 4181474.621695], [15298077.88425, 4123196.229755], [15370925.874175, 4123196.229755], [15458343.462085, 4196044.21968], [15443773.8641, 4123196.229755], [15502052.25604, 4166905.02371], [15531191.45201, 4210613.817665], [15574900.245965, 4254322.61162], [15604039.441935, 4239753.013635], [15574900.245965, 4196044.21968], [15574900.245965, 4152335.425725], [15633178.637905, 4196044.21968], [15647748.23589, 4254322.61162], [15676887.43186, 4268892.209605], [15633178.637905, 4327170.601545], [15676887.43186, 4429157.78744], [15691457.029845, 4589423.365275], [15720596.225815, 4647701.757215], [15764305.01977, 4633132.15923], [15764305.01977, 4720549.74714], [15808013.813725, 4807967.33505], [15778874.617755, 4939093.716915], [15749735.421785, 4968232.912885], [15749735.421785, 5084789.696765], [15720596.225815, 5055650.500795], [15676887.43186, 5084789.696765]]]]},
    },
    9: {
        "geometry": POINT_paris,
        "size": 1,
        "return_value": {'type': 'Point', 'coordinates': [2.0, 49.0]},
    },
    10: {
        "geometry": LINESTRING_loire,
        "size": 10,
        "return_value": {'type': 'LineString', 'coordinates': [[0.0, 50.0], [0.0, 40.0]]},
    },
    11: {
        "geometry": LINESTRING_loire,
        "size": 10,
        "return_value": {'type': 'LineString', 'coordinates': [[0.0, 50.0], [0.0, 40.0]]},
    },
    12: {
        "geometry": POLYGON_france,
        "size": 10,
        "return_value": {'type': 'Polygon', 'coordinates': [[[0.0, 50.0], [0.0, 40.0], [10.0, 40.0], [10.0, 50.0], [0.0, 50.0]]]},
    },
    13: {
        "geometry": {"type": "Polygon", "coordinates": square_polygon_coordinates},
        "size": 10,
        "return_value": {'type': 'Polygon', 'coordinates': []},
    },
    14: {
        "geometry": POLYGON_france,
        "size": 100,
        "return_value": {'type': 'Polygon', 'coordinates': []},
    },
    15: {
        "geometry": {"type": "Polygon", "coordinates": france_with_lake_berre_as_hole_4326_coordinates},
        "size": 10,
        "return_value": {'type': 'Polygon',  'coordinates': [[[0.0, 50.0], [0.0, 40.0], [10.0, 40.0], [10.0, 50.0], [0.0, 50.0]]]},
    },
    16: {
        "geometry": {"type": "Polygon", "coordinates": france_with_corse_and_berre_4326_coordinates[0]},
        "size": 10,
        "return_value": {'type': 'Polygon',  'coordinates': [[[0.0, 50.0], [0.0, 40.0], [10.0, 40.0], [10.0, 50.0], [0.0, 50.0]]]},
    },
    17: {
        "geometry": MULTIPOLYGON_france_with_corse_and_berre,
        "size": 10,
        "return_value": {'type': 'MultiPolygon',  'coordinates': [[[[0.0, 50.0], [0.0, 40.0], [10.0, 40.0], [10.0, 50.0], [0.0, 50.0]]]]},
    },
    18: {
        "geometry": GEOMETRYCOLLECTION_paris_tokyo_loire_katsuragawa_river_france_japan_3857,
        "size": 0.01,
        "return_value": {"type":"GeometryCollection","geometries":[{"type":"MultiPoint","coordinates":[[261473.94,6250010.11],[15557242.85,4257415.09]]},{"type":"MultiLineString","coordinates":[[[-237872.03,5988382.54],[-209743.21,5987159.55],[-198124.78,5976152.62],[-174276.42,5974318.13],[-154097.05,5986548.06],[-145536.1,5998777.98],[-119241.76,6002446.96],[-104565.85,6003669.95],[-88055.46,6004281.45],[-78271.52,6004281.45],[-66653.09,6009173.42],[-52588.68,6009173.42],[-37301.27,6009173.42],[-32409.3,6008561.92],[-23236.86,5996331.99],[-4891.97,5983490.57],[9172.44,5977987.11],[18344.89,5980433.09],[48919.7,5996943.49],[67264.58,6001223.96],[91724.43,6009784.91],[116184.28,6010396.41],[149205.08,6032410.27],[155320.04,6045863.19],[181002.88,6060539.1],[182225.88,6071546.03],[194455.8,6079495.48],[204851.24,6083775.96],[218915.65,6089890.92],[245209.99,6084387.45],[257439.91,6077049.5],[295352.68,6051978.15],[307582.6,6038525.23],[328984.97,6018957.36],[317366.54,5998166.48],[342437.89,5969426.16],[344883.87,5941297.33],[389523.1,5912557.01],[409702.47,5892377.64],[412759.95,5881982.2],[426824.37,5861802.83],[447615.24,5848961.4],[451284.21,5812271.63],[452507.21,5782919.81],[448838.23,5766409.41],[457399.18,5755402.48],[469017.61,5738280.59],[465348.63,5710151.76],[473298.08,5695475.85],[468406.11,5678965.45],[461068.15,5656951.59],[448838.23,5654811.35],[437066.93,5651753.87],[436608.31,5643498.67],[435385.31,5636772.21],[440583.03,5624695.16],[434468.07,5621943.43],[435538.19,5617815.83],[437831.3,5613229.61],[435232.44,5604821.54]],[[15075140.03,4120873.07],[15084083.16,4126223.66],[15096313.09,4135243.23],[15104262.54,4148543.27],[15109918.88,4153588.12],[15110262.84,4155919.45],[15106899.61,4163639.59],[15105065.13,4163639.59],[15100937.53,4167958.28],[15092644.11,4166888.16],[15089252.22,4171034.87],[15085115.06,4176481.01],[15085678.78,4179729.58],[15082974.82,4181449.41],[15084637.33,4184449.57],[15085621.46,4184755.32],[15085726.56,4183828.52],[15087914.57,4183508.44],[15088588.17,4181855.49],[15091387.68,4181329.98],[15092431.52,4182767.95],[15091777.03,4183682.81],[15093140.95,4183494.1],[15095223.86,4182710.62],[15095988.23,4181850.71],[15099141.26,4182901.72],[15098567.98,4184841.31],[15100469.35,4187115.31],[15103259.3,4189274.65],[15104014.12,4190640.97],[15106297.67,4190870.28],[15107119.37,4190144.13],[15107377.35,4191443.56],[15107931.51,4192676.1],[15108867.87,4191271.57],[15110071.75,4192504.12],[15111356.85,4191615.54],[15112087.78,4192284.36],[15112637.17,4191343.23],[15112938.14,4191711.08],[15114299.67,4191854.4],[15114925.5,4194090.19],[15114743.96,4195962.89]]]},{"type":"MultiPolygon","coordinates":[[[[2.46,51.12],[1.71,50.88],[1.71,50.12],[0.4,49.78],[0.04,49.53],[0.35,49.35],[-1.1,49.24],[-1.27,49.67],[-1.8,49.67],[-1.58,49.24],[-1.36,48.6],[-2.59,48.46],[-3.03,48.78],[-4.61,48.66],[-4.75,48.34],[-4.39,48.37],[-4.22,48.17],[-4.61,48.08],[-4.35,47.72],[-4.04,47.99],[-2.81,47.69],[-2.02,47.07],[-2.24,46.92],[-1.23,46.29],[-1.01,45.77],[-0.66,45.12],[-1.14,45.49],[-1.14,44.37],[-1.76,43.29],[0.57,42.65],[0.66,42.88],[1.89,42.46],[3.25,42.36],[2.94,42.97],[4.17,43.52],[4.92,43.48],[5.98,43.1],[6.46,43.2],[7.56,43.71],[7.6,44.09],[7.03,44.15],[6.72,45.03],[6.99,45.61],[6.9,46.35],[6.15,46.01],[6.11,46.5],[6.81,46.98],[7.56,47.55],[7.65,48.05],[8.22,48.98],[6.72,49.1],[6.42,49.47],[5.71,49.41],[4.61,50.01],[2.9,50.63],[2.46,51.12]]],[[[140.89,41.53],[139.91,40.66],[140.04,39.45],[139.66,38.58],[138.8,37.81],[137.26,36.74],[136.91,37.06],[137.4,37.47],[136.67,37.39],[136.78,36.77],[135.9,35.98],[136.03,35.64],[135.46,35.46],[135.22,35.84],[133.46,35.48],[133.2,35.59],[132.63,35.48],[132.71,35.23],[131.4,34.43],[130.87,34.34],[131.02,33.96],[131.7,34.05],[132.34,33.82],[132.34,34.42],[132.71,34.29],[133.37,34.43],[133.86,34.36],[134.47,34.76],[135,34.67],[135.4,34.76],[135.24,34.34],[135.64,33.45],[136.38,34.18],[136.87,34.47],[136.69,35.14],[137.48,34.67],[138.14,34.69],[138.89,35.23],[138.71,34.65],[139.2,34.99],[139.48,35.35],[139.9,35.69],[140.19,35.57],[139.88,35.21],[139.86,34.94],[140.45,35.23],[140.54,35.66],[140.84,35.75],[140.45,36.21],[140.8,36.95],[140.93,38.1],[141.17,38.48],[141.59,38.36],[141.59,38.96],[142.03,39.59],[141.72,40.46],[141.44,40.7],[141.46,41.46],[141.22,41.29],[140.89,41.53]]]]}]}
    },
    19: {
        "geometry": GEOMETRYCOLLECTION_paris_tokyo_loire_katsuragawa_river_france_japan,
        "size": 1,
        "return_value": {"type":"GeometryCollection","geometries":[{"type":"MultiPoint","coordinates":[[2,49],[140,36]]},{"type":"MultiLineString","coordinates":[[[-2,47],[-1,47],[0,47],[1,47],[1,48],[2,48],[3,48],[3,47],[4,47],[4,46],[4,45]],[[135,35],[136,35],[135,35],[136,35]]]},{"type":"MultiPolygon","coordinates":[[[[2,51],[2,50],[0,50],[0,49],[-1,49],[-1,50],[-2,50],[-2,49],[-1,49],[-3,48],[-3,49],[-5,49],[-5,48],[-4,48],[-5,48],[-4,48],[-3,48],[-2,47],[-1,46],[-1,45],[-1,44],[-2,43],[1,43],[2,42],[3,42],[3,43],[4,44],[5,43],[6,43],[8,44],[7,44],[7,45],[7,46],[6,46],[7,47],[8,48],[8,49],[7,49],[6,49],[5,50],[3,51],[2,51]]],[[[141,42],[140,41],[140,39],[139,38],[137,37],[136,36],[135,35],[135,36],[133,35],[133,36],[133,35],[131,34],[132,34],[133,34],[134,34],[134,35],[135,35],[135,34],[136,33],[136,34],[137,34],[137,35],[138,35],[139,35],[140,36],[140,35],[141,36],[140,36],[141,37],[141,38],[142,38],[142,39],[142,40],[141,41],[141,42]]]]}]}
    },
    20: {
        "geometry": GEOMETRYCOLLECTION_paris_tokyo_loire_katsuragawa_river_france_japan,
        "size": 100,
        "return_value": {"type":"GeometryCollection","geometries":[{"type":"MultiPoint","coordinates":[[0,0],[100,0]]}]}
    },
    21: {
        "geometry": GEOMETRYCOLLECTION_paris_tokyo_loire_katsuragawa_river_france_japan,
        "size": 1000,
        "return_value": {"type":"GeometryCollection","geometries":[{"type":"MultiPoint","coordinates":[[0,0]]}]}
    },
}

def test_all():
    # snap_vertex
    print(test_function(snap_vertex, snap_vertex_parameters))

    # snap_coordinates
    print(test_function(snap_coordinates, snap_coordinates_parameters))

    # snap_to_grid
    print(test_function(snap_to_grid, snap_to_grid_parameters))

if __name__ == '__main__':
    test_all()