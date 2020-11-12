from geoformat_lib.conversion.geometry_conversion import (
    geometry_to_wkb,
    wkb_to_geometry
)


def feature_serialize(feature):
    serialized_feature = {}
    if 'attributes' in feature:
        serialized_feature["attributes"] = str(feature['attributes'])

    if 'geometry' in feature:
        serialized_feature["geometry"] = geometry_to_wkb(feature['geometry'])

    return serialized_feature


def feature_deserialize(serialized_feature, bbox=True):
    feature = {}
    if "attributes" in serialized_feature:
        feature["attributes"] = eval(serialized_feature["attributes"])
    if "geometry" in serialized_feature:
        feature["geometry"] = wkb_to_geometry(serialized_feature["geometry"], bbox=bbox)

    return feature


