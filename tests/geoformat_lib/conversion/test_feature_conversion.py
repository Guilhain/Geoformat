from tests.test_all import test_function

from geoformat_lib.conversion.feature_conversion import (
    feature_serialize,
    feature_deserialize
)

from tests.data.features import (
    feature_dpt_geometry_only_a,
    feature_dpt_data_only_a,
    feature_dpt_data_and_geometry_a
)

from geoformat_lib.conversion.geometry_conversion import geometry_to_wkb


feature_serialize_parameters = {
    0: {
        "feature": feature_dpt_data_only_a,
        "return_value": {"attributes": str(feature_dpt_data_only_a['attributes'])}
    },
    1: {
        "feature": feature_dpt_geometry_only_a,
        "return_value": {"geometry": geometry_to_wkb(feature_dpt_geometry_only_a['geometry'])}
    },
    2: {
        "feature": feature_dpt_data_and_geometry_a,
        "return_value": {"attributes": str(feature_dpt_data_only_a['attributes']),
                         "geometry": geometry_to_wkb(feature_dpt_geometry_only_a['geometry'])}
    }
}

feature_deserialize_parameters = {
    0: {
        "serialized_feature": {"attributes": str(feature_dpt_data_only_a['attributes'])},
        "bbox": True,
        "return_value":feature_dpt_data_only_a,
    },
    1: {
        "serialized_feature": {"attributes": str(feature_dpt_data_only_a['attributes'])},
        "bbox": False,
        "return_value":feature_dpt_data_only_a,
    },
    2: {
        "serialized_feature": {"geometry": geometry_to_wkb(feature_dpt_geometry_only_a['geometry'])},
        "bbox": True,
        "return_value": feature_dpt_geometry_only_a,
    },
    3: {
        "serialized_feature": {"geometry": geometry_to_wkb(feature_dpt_geometry_only_a['geometry'])},
        "bbox": False,
        "return_value": {"geometry": {'type':  feature_dpt_geometry_only_a['geometry']['type'], 'coordinates': feature_dpt_geometry_only_a['geometry']['coordinates']}},
    },
    4: {
        "serialized_feature": {
            "geometry": geometry_to_wkb(feature_dpt_geometry_only_a['geometry']),
            "attributes": str(feature_dpt_data_only_a['attributes'])
        },
        "bbox": True,
        "return_value": {
            "attributes": feature_dpt_data_only_a["attributes"],
            "geometry": feature_dpt_geometry_only_a["geometry"]
        }
    },
    5: {
        "serialized_feature": {
            "attributes": str(feature_dpt_data_only_a['attributes']),
            "geometry": geometry_to_wkb(feature_dpt_geometry_only_a['geometry'])
        },
        "bbox": False,
        "return_value": {
            "attributes": feature_dpt_data_and_geometry_a['attributes'],
            "geometry": {
                'type': feature_dpt_data_and_geometry_a['geometry']['type'],
                "coordinates": feature_dpt_data_and_geometry_a['geometry']['coordinates']
            },
        }
    }
}


def test_all():
    # feature_serialize_parameters
    print(test_function(feature_serialize, feature_serialize_parameters))

    # feature_deserialize_parameters
    print(test_function(feature_deserialize, feature_deserialize_parameters))


if __name__ == '__main__':
    test_all()
