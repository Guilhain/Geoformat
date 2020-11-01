import datetime

from tests.data.geometries import (
    POINT,
    POINT_EMPTY,
    MULTIPOINT,
    MULTIPOINT_EMPTY,
    LINESTRING,
    LINESTRING_EMPTY,
    MULTILINESTRING,
    MULTILINESTRING_EMPTY,
    POLYGON,
    POLYGON_EMPTY,
    MULTIPOLYGON,
    MULTIPOLYGON_EMPTY,
    GEOMETRYCOLLECTION,
    GEOMETRYCOLLECTION_EMPTY,
    GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES
)

date_time_value = datetime.datetime(year=2020, month=3, day=31, hour=11, minute=22, second=10, microsecond=999)
date_value = date_time_value.date()
time_value = date_time_value.time()

# FEATURE ATTRIBUTES ONLY
feature_attributes_only = {
    "attributes":
        {
            "field_integer": 586,
            "field_integer_list": [5879, 8557],
            "field_real": 8789.,
            "field_real_list": [89798.3654, 8757.97568],
            "field_string": "salut",
            "field_string_list": ["bonjour", "monsieur"],
            "field_date": date_value,
            "field_time": time_value,
            "field_datetime": date_time_value,
            "field_binary": b'\x00\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01?\xf0\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00',
            "field_boolean": True
        }
}


# 3 FEATURES WITH SAME ATTRIBUTES STRUCTURE (NAMED ALFA)
feature_structure_alpha_1 = {"attributes": {
            "field_integer": 586.,  # 0
            "field_integer_list": "[5879, 8557]",  # 1
            "field_real": "8789.98",  # 2
            "field_real_list": "[89798.3654, 8757.]",  # 3
            "field_string": None,  # 4
            # missing intentionaly field_string_list  # 9
            "field_date": date_value,  # 5
            "field_time": '18:41:04',  # 6
            # missing intentionaly date_time  # 10
            "field_binary": "b'\\x00\\x00\\x00\\x00\\x04\\x00\\x00\\x00\\x02\\x00\\x00\\x00\\x00\\x01\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x00\\x01?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00?\\xf0\\x00\\x00\\x00\\x00\\x00\\x00'",  # 7
            "field_boolean": True,  # 8
            #"field_none": None,
        }
}

feature_structure_alpha_2 = {"attributes": {
            "field_integer": 1466.,
            "field_integer_list": [987, 2345.],
            "field_real": 8789,
            "field_real_list": [2, 5],
            "field_string": "salut",
            "field_string_list": "['hi', 'mister']",
            # missing intentionaly field_date
            "field_time": time_value,
            "field_datetime": date_time_value,
            "field_binary": b'\x00\x00\x00\x00\x01@\xef\xf3k\n=p\xa4@\xbd\xe6\x8b\x02\x0cI\xba',
            "field_boolean": False,
            #"field_none": None,
        }
}

feature_structure_alpha_3 = {
    "attributes": {
            "field_integer": 149.,
            "field_integer_list": [987, 2345.],
            "field_real": 8789,
            "field_real_list": [2, 5],
            "field_string": date_time_value,
            "field_string_list": "['hi', 'mister']",
            # missing intentionaly field_date
            "field_time": time_value,
            "field_datetime": date_time_value,
            "field_binary": None,
            "field_boolean": 1,
            # "field_none": None,
    }
}

# FEATURE GEOMETRY ONLY
feature_geometry_only_a = {
            "geometry": {
                "type": "Polygon",
                "bbox": (
                    382932.3000000679,
                    6743442.20000129,
                    474394.400000041,
                    6833996.200001025,
                ),
                "coordinates": [
                    [
                        [399495.0, 6830885.0],
                        [398130.0, 6822559.0],
                        [400321.0, 6810723.0],
                        [395852.0, 6803336.0],
                        [398626.0, 6784333.0],
                        [400465.0, 6781914.0],
                        [400197.0, 6773697.0],
                        [394099.0, 6773357.0],
                        [390140.0, 6770978.0],
                        [386941.0, 6760260.0],
                        [382932.0, 6754022.0],
                        [389872.0, 6749698.0],
                        [393110.0, 6750366.0],
                        [402067.0, 6747685.0],
                        [404251.0, 6751414.0],
                        [412442.0, 6746090.0],
                        [419671.0, 6744167.0],
                        [429458.0, 6743442.0],
                        [440863.0, 6746201.0],
                        [446732.0, 6745443.0],
                        [446459.0, 6750432.0],
                        [442128.0, 6753611.0],
                        [448124.0, 6758669.0],
                        [447308.0, 6764356.0],
                        [455060.0, 6767070.0],
                        [451057.0, 6776681.0],
                        [459373.0, 6778102.0],
                        [460615.0, 6783387.0],
                        [458409.0, 6789055.0],
                        [466280.0, 6794064.0],
                        [465298.0, 6799724.0],
                        [467628.0, 6811401.0],
                        [473893.0, 6813452.0],
                        [474394.0, 6821359.0],
                        [467262.0, 6822174.0],
                        [466087.0, 6830999.0],
                        [463434.0, 6833996.0],
                        [457920.0, 6827997.0],
                        [451256.0, 6826715.0],
                        [446687.0, 6829012.0],
                        [441174.0, 6828584.0],
                        [437568.0, 6825109.0],
                        [429868.0, 6822252.0],
                        [422197.0, 6821752.0],
                        [414934.0, 6829326.0],
                        [407934.0, 6831360.0],
                        [404267.0, 6828490.0],
                        [399495.0, 6830885.0],
                    ]
                ],
            }
        }  # i_feat 10 in geolayer_geometry_only
feature_geometry_only_b = {
            "geometry": {
                "type": "Polygon",
                "bbox": (
                    698137.4000000003,
                    6861428.200000933,
                    790134.3999999897,
                    6996999.700000562,
                ),
                "coordinates": [
                    [
                        [776081.0, 6923412.0],
                        [775403.0, 6934852.0],
                        [777906.0, 6941851.0],
                        [774574.0, 6946610.0],
                        [779463.0, 6948255.0],
                        [781387.0, 6953785.0],
                        [790134.0, 6962730.0],
                        [787172.0, 6965431.0],
                        [789845.0, 6973793.0],
                        [788558.0, 6985051.0],
                        [781905.0, 6987282.0],
                        [778060.0, 6986162.0],
                        [770359.0, 6988977.0],
                        [766237.0, 6992385.0],
                        [753505.0, 6995276.0],
                        [751253.0, 6997000.0],
                        [744014.0, 6992056.0],
                        [739058.0, 6995179.0],
                        [735248.0, 6991264.0],
                        [725313.0, 6993104.0],
                        [720100.0, 6990781.0],
                        [716534.0, 6992565.0],
                        [712391.0, 6990404.0],
                        [713833.0, 6986563.0],
                        [708480.0, 6979518.0],
                        [705667.0, 6969289.0],
                        [708546.0, 6956332.0],
                        [707064.0, 6950845.0],
                        [709520.0, 6938240.0],
                        [706939.0, 6934901.0],
                        [711648.0, 6928031.0],
                        [706805.0, 6926038.0],
                        [706929.0, 6919738.0],
                        [698137.0, 6911415.0],
                        [701957.0, 6908433.0],
                        [704672.0, 6899225.0],
                        [710189.0, 6894765.0],
                        [705248.0, 6890863.0],
                        [712067.0, 6888882.0],
                        [712559.0, 6879371.0],
                        [722321.0, 6872132.0],
                        [724211.0, 6867685.0],
                        [729581.0, 6862815.0],
                        [735603.0, 6861428.0],
                        [738742.0, 6868146.0],
                        [744067.0, 6871735.0],
                        [747254.0, 6882494.0],
                        [743801.0, 6891376.0],
                        [745398.0, 6894771.0],
                        [751361.0, 6898188.0],
                        [747051.0, 6913033.0],
                        [761575.0, 6918670.0],
                        [767112.0, 6923360.0],
                        [775242.0, 6918312.0],
                        [776081.0, 6923412.0],
                    ]
                ],
            }
        }  # i_feat 21 in geolayer_geometry_only
feature_geometry_only_c = {
            "geometry": {
                "type": "Polygon",
                "bbox": (
                    598361.2000000152,
                    6867928.0000009155,
                    670084.3000000045,
                    6904386.500000815,
                ),
                "coordinates": [
                    [
                        [598361.0, 6887345.0],
                        [603102.0, 6887292.0],
                        [606678.0, 6883543.0],
                        [614076.0, 6886919.0],
                        [622312.0, 6880731.0],
                        [628641.0, 6878089.0],
                        [633062.0, 6879807.0],
                        [641836.0, 6872490.0],
                        [641404.0, 6867928.0],
                        [648071.0, 6872567.0],
                        [653619.0, 6875101.0],
                        [660416.0, 6872923.0],
                        [667303.0, 6878971.0],
                        [670084.0, 6886723.0],
                        [659205.0, 6894147.0],
                        [652314.0, 6895981.0],
                        [649761.0, 6898738.0],
                        [645465.0, 6895048.0],
                        [633020.0, 6901508.0],
                        [626847.0, 6897876.0],
                        [618689.0, 6896449.0],
                        [612180.0, 6899061.0],
                        [608283.0, 6898554.0],
                        [605624.0, 6904387.0],
                        [603501.0, 6902160.0],
                        [601892.0, 6893098.0],
                        [598361.0, 6887345.0],
                    ]
                ],
            }
        }  # i_feat 70 in geolayer_geometry_only

feature_geometry_only_point = {"geometry": POINT}
feature_geometry_only_point_empty = {"geometry": POINT_EMPTY}
feature_geometry_only_linestring = {"geometry": LINESTRING}
feature_geometry_only_linestring_empty = {"geometry": LINESTRING_EMPTY}
feature_geometry_only_polygon = {"geometry": POLYGON}
feature_geometry_only_polygon_empty = {"geometry": POLYGON_EMPTY}
feature_geometry_only_multipoint = {"geometry": MULTIPOINT}
feature_geometry_only_multipoint_empty = {"geometry": MULTIPOINT_EMPTY}
feature_geometry_only_multilinestring = {"geometry": MULTILINESTRING}
feature_geometry_only_multilinestring_empty = {"geometry": MULTILINESTRING_EMPTY}
feature_geometry_only_multipolygon = {"geometry": MULTIPOLYGON}
feature_geometry_only_multipolygon_empty = {"geometry": MULTIPOLYGON_EMPTY}
feature_geometry_only_collection = {"geometry": GEOMETRYCOLLECTION}
feature_geometry_only_collection_empty = {"geometry": GEOMETRYCOLLECTION_EMPTY}
feature_geometry_only_collection_with_empty_geometries = {"geometry": GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES}


# FEATURES LIST
feature_list_attribute_only = [feature_attributes_only]
feature_list_geometry_only = [feature_geometry_only_a, feature_geometry_only_b, feature_geometry_only_c]
feature_list_geometry_only_with_all_geometries = [
    feature_geometry_only_point,
    feature_geometry_only_point_empty,
    feature_geometry_only_linestring,
    feature_geometry_only_linestring_empty,
    feature_geometry_only_polygon,
    feature_geometry_only_polygon_empty,
    feature_geometry_only_multipoint,
    feature_geometry_only_multipoint_empty,
    feature_geometry_only_multilinestring,
    feature_geometry_only_multilinestring_empty,
    feature_geometry_only_multipolygon,
    feature_geometry_only_multipolygon_empty,
    feature_geometry_only_collection,
    feature_geometry_only_collection_empty,
    feature_geometry_only_collection_with_empty_geometries
]
feature_list_structure_alpha = [feature_structure_alpha_1, feature_structure_alpha_2, feature_structure_alpha_3]