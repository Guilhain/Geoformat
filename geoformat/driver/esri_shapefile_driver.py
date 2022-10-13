import copy
from pathlib import Path
import shapefile

import geoformat
from geoformat.conf.fields_variable import (
    geoformat_field_type_to_shapefile_field_type,
    python_type_to_geoformat_field_type,
    shapefile_max_width,
)
from geoformat.conf.path import path_to_file_path
from geoformat.conf.error_messages import geometry_type_does_not_match
from geoformat.conf.geometry_variable import GEOFORMAT_GEOMETRY_TYPE
from geoformat.conversion.feature_conversion import features_fields_type_scan
from geoformat.conversion.fields_conversion import recast_field_value
from geoformat.conversion.metadata_conversion import determine_width
from tests.data.geolayers import (
    geolayer_attributes_only,
    geolayer_geometry_only_all_geometries_type,
    geolayer_fr_dept_data_and_geometry_4326_precision_6,
    geolayer_fr_dept_data_and_geometry,
)

shapefile_driver_function_dict = {
    "driver_formating": {
        "geometry_mapping": {
            "Point": 'Point',
            "LineString": 'LineString',
            "Polygon": "Polygon",
            "MultiPoint": "MultiPoint",
            "MultiLineString": "LineString",
            "MultiPolygon": "Polygon",
            "GeometryCollection": "SPLIT_BY_GEOMETRY_TYPE"
        },
        "geometry_type": {
            None: 0,
            "Point": 1,
            "LineString": 3,
            "MultiLineString": 3,
            "Polygon": 5,
            "MultiPolygon": 5,
            "MultiPoint": 8,
        },
        "field_recast": True,
        "format_field_type": {
            "IntegerList": str,
            "RealList": str,
            "StringList": str,
            "Time": str,
            "DateTime": str,
            "Binary": str,
        },
        "field_type_necessary_metadata": {
            "C": {"width"},
            "N": {"width", "precision"},
            "F": {"width", "precision"},
            "L": None,
            "D": None,
        },
        "format_feature_data": {
            "D": {
                "module": "geoformat",
                "function_name": "format_datetime_object_to_str_value",
                "need_parameters_name": "datetime_value",
                "default_parameters": {"format": ["year", "month", "day"]},
            }
        }
    },
    "layer_creator": {
        "create_layer": {
            "module": "shapefile",
            "function_name": "Writer",
            "need_parameters": {"target": "PATH", "shapeType": "OUTPUT_GEOMETRY_TYPE"},
            "default_parameters": {"autoBalance": False},
        },
        "create_field": {
            "function_name": "field",
            "module":  "create_layer",
            "method_child_from": "create_layer",
            "need_parameters_name":  {
                'name': 'field_name',
                'fieldType': 'type',
                'size': "width",
                'decimal': 'precision'},
            "default_field": {"id": {"type": 'Integer'}}
        },
        "create_feature_attributes": {
            "function_name": "record",
            "module": "create_layer",
            "need_parameters_name": "recordList",   # we can use recordDict too
            "method_child_from": "create_layer"
        },
        "create_feature_geometry": {
            "function_name": "shape",
            "need_parameters_name": "recordList",   # we can use recordDict too
            "method_child_from": "create_layer"
        },
    }
}

def _get_module(metadata_dict, locals_var=None):

    if locals_var is None:
        locals_var = {}
    # else:
    #     print('locals_var', locals_var.keys())
    module_name = metadata_dict.get("module")

    if module_name in locals_var:
        module = locals_var[module_name]
    # if module is string we have to import it
    else:
        module = __import__(
            name=module_name,
            locals=None,
            globals=None,
            fromlist=metadata_dict.get("function_name", ()),
            level=0,
        )

    return module


def _get_function(metadata_dict, locals_var=None):
    module = _get_module(metadata_dict, locals_var=locals_var)
    function_name = metadata_dict["function_name"]
    # get function
    function = getattr(module, function_name)

    return function


def _get_driver_geometry_type_matching_i_feat_and_geometry_type_filter(
    geolayer, geometry_type_mapping
):
    driver_geometry_type_matching_i_feat = {}
    driver_i_feat_geometry_to_filter = {}
    # loop on each features
    for i_feat, feature in geolayer["features"].items():
        if feature.get("geometry"):
            geometry = feature["geometry"]
            geometry_type = geometry["type"]
            group_geometry_key = geometry_type_mapping[geometry_type]
            # put geometry(ies) in a list
            if group_geometry_key == "SPLIT_BY_GEOMETRY_TYPE":
                geometry_list = geometry["geometries"]

            else:
                geometry_list = [geometry]
            # TODO driver_geometry_type_matching_i_feat must be like this :
            #   { 'Point':  [i_feat: [i_geom, ... , i_geom_i]]  :
            #   * if there is many i_geom then we have to duplicate feature
            #   * if i_geom is at None we have to create an empty geometry (in case of empty GeometryCollection)
            # loop on geometries
            if geometry_list:
                for i_geom, geometry_in_list in enumerate(geometry_list):
                    geometry_in_list_type = geometry_in_list["type"]
                    group_geometry_key_in_list = geometry_type_mapping[
                        geometry_in_list_type
                    ]
                    if driver_geometry_type_matching_i_feat.get(
                        group_geometry_key_in_list
                    ):
                        driver_geometry_type_matching_i_feat[
                            group_geometry_key_in_list
                        ].append(i_feat)
                    else:
                        driver_geometry_type_matching_i_feat[
                            group_geometry_key_in_list
                        ] = [i_feat]

                    i_feat_matching_geom = {
                        "i_feat": i_feat,
                        "i_geom": i_geom,
                        "feature_geometry": geometry_in_list,
                    }
                    if driver_i_feat_geometry_to_filter.get(group_geometry_key_in_list):
                        driver_i_feat_geometry_to_filter[
                            group_geometry_key_in_list
                        ].append(i_feat_matching_geom)
                        # if i_feat in driver_i_feat_geometry_to_filter[group_geometry_key_in_list]:
                        #     driver_i_feat_geometry_to_filter[group_geometry_key_in_list][i_feat].append(i_geom)
                        # else:
                        #     driver_i_feat_geometry_to_filter[group_geometry_key_in_list][i_feat] = [i_geom]
                    else:
                        driver_i_feat_geometry_to_filter[group_geometry_key_in_list] = [
                            i_feat_matching_geom
                        ]
            # if no geometries
            else:
                pass

    return driver_geometry_type_matching_i_feat, driver_i_feat_geometry_to_filter


def _format_coordinates_for_pyshp(geometry):
    """
    return geometry coordinates dict formatted to PyShp lib formatting coordinates.

    :param: Geoformat geometry.
    :return: dict with input variable with associated data in it for writing geometry in pyshp.
    """
    geometry_type = geometry.get("type")
    if geometry_type.upper() in GEOFORMAT_GEOMETRY_TYPE:
        geometry_coordinates = geometry.get("coordinates")
        return_coordinates = {}
        if geometry_type == "Point":
            return_coordinates = {
                "x": geometry_coordinates[0],
                "y": geometry_coordinates[1],
            }
        elif geometry_type == "LineString":
            return_coordinates = {"lines": [geometry_coordinates]}
        elif geometry_type == "Polygon":
            return_coordinates = {"polys": geometry_coordinates}
        elif geometry_type == "MultiPoint":
            return_coordinates = {"points": geometry_coordinates}
        elif geometry_type == "MultiLineString":
            return_coordinates = {"lines": geometry_coordinates}
        elif geometry_type == "MultiPolygon":
            flat_coordinates = []
            for poly in geometry_coordinates:
                flat_coordinates = flat_coordinates + poly
            return_coordinates = {"polys": flat_coordinates}
    else:
        raise Exception(f"{geometry_type} not allowed")

    return return_coordinates


def check_fields_metadata(_geolayer, _driver_parameters):
    """
    Scan geolayer's metadata and use driver parameters to check if fields must be recast or not.
    If field(s) must be recast this function return a dict formatted like this :
        {
            field_name: {     # field name that must be recast
                "recast_value_to_python_type": # python type of recasting,
                "recast_value_to_output_type": # output format type (depend of driver)
                "resize_value_width": # new value's width,
                "resize_value_precision": # new value's precision}
        }

    :param _geolayer:
    :param feature_recast:
    :param field_recast:
    :return:
    """
    field_recast = _driver_parameters.get("field_recast", False)
    # scan field metadata to check if field must have to be recast
    fields_metadata = _geolayer["metadata"].get("fields", {})
    recast_field_mapping = {}
    recast_field_scan_list = []
    for field_name, field_metadata in fields_metadata.items():
        # check if field geoformat must be recast in output format
        recast_to_python_type = _driver_parameters["driver_formating"][
            "format_field_type"
        ].get(field_metadata["type"], None)
        if recast_to_python_type:
            recast_field_mapping[field_name] = {
                "recast_value_to_python_type": recast_to_python_type,
                "recast_value_to_output_type": geoformat_field_type_to_shapefile_field_type[
                    python_type_to_geoformat_field_type[recast_to_python_type]
                ],
                "resize_value_width": None,
                "resize_value_precision": None,
            }
        # if recasting is necessary
        if recast_to_python_type is not None:
            if field_recast is True:
                recast_field_scan_list.append(field_name)

    # scan all fields that will be recast to have information about (width and precision)
    if field_recast and recast_field_scan_list:
        # scan values that must be recast
        field_scan = features_fields_type_scan(
            geolayer_or_feature_list=_geolayer,
            field_name_filter=recast_field_scan_list,
            try_to_force_type=False,
        )

        # put result in output dict
        for field_name in recast_field_scan_list:
            field_name_scan_dict = field_scan[field_name]
            recast_field_name_dict = recast_field_mapping[field_name]
            recast_to_python_type = recast_field_name_dict[
                "recast_value_to_python_type"
            ]
            recast_to_shapefile_type = recast_field_name_dict[
                "recast_value_to_output_type"
            ]
            # get needed metadata
            output_field_type_metadata_need = _driver_parameters[
                "field_type_necessary_metadata"
            ][recast_to_shapefile_type]
            if "width" in output_field_type_metadata_need:
                field_in_list = False
                if isinstance(recast_to_python_type, tuple):
                    field_in_list = True
                field_name_width = determine_width(
                    field_type=recast_to_python_type,
                    field_in_list=field_in_list,
                    field_width_str=field_name_scan_dict["field_width_str"],
                    field_width_float=field_name_scan_dict["field_width_float"],
                    field_width_list=field_name_scan_dict["field_width_list"],
                    max_width=shapefile_max_width,
                )
                recast_field_name_dict["resize_value_width"] = field_name_width

            if "precision" in output_field_type_metadata_need:
                recast_field_name_dict["resize_value_precision"] = field_name_scan_dict[
                    "field_precision"
                ]

    return recast_field_mapping


def geoformat_feature_to_shapefile_feature(
    feature,
    shapefile_fields_metadata,
    recast_field_mapping,
    shapefile_format_value,
    format_output="DICT_FIELD_NAME_VALUE",
    locals_var=None,
):
    output_feature = copy.deepcopy(feature)
    # attributes
    feature_attributes = output_feature.get("attributes", {})
    if feature_attributes:
        # recast field if necessary
        for field_name, field_name_recast in recast_field_mapping.items():
            feature_attributes[field_name] = recast_field_value(
                field_value=feature_attributes[field_name],
                recast_value_to_python_type=field_name_recast[
                    "recast_value_to_python_type"
                ],
                # recast_value_in_list=field_name_recast['recast_value_in_list'],
                resize_value_width=field_name_recast["resize_value_width"],
                resize_value_precision=field_name_recast["resize_value_precision"],
            )
        # reformat data
        if shapefile_format_value:
            for field_name, shp_field_metadata in shapefile_fields_metadata.items():
                reformat_dict_for_field_type = shapefile_format_value.get(
                    shp_field_metadata.get("fieldType")
                )
                if reformat_dict_for_field_type:
                    # get reformat_function
                    reformat_function = _get_function(
                        reformat_dict_for_field_type, locals_var=locals_var
                    )
                    # init parameters
                    parameters = reformat_dict_for_field_type["default_parameters"]
                    # add value to reformat in parameters
                    parameters[
                        reformat_dict_for_field_type["need_parameters_name"]
                    ] = feature_attributes[field_name]
                    # rewrite in feature data with reformat function
                    feature_attributes[field_name] = reformat_function(**parameters)

    # for field_name in feature_attributes:
    #     geoformat_field_type

    # geometry
    feature_geometry = feature.get("geometry", {})

    return output_feature


def get_file_path(_geolayer, _path, _overwrite, _add_extension):
    if _add_extension:
        _add_extension = ".shp"

    # check input path and deduce output path
    output_path = path_to_file_path(
        path=_path,
        geolayer_name=_geolayer["metadata"]["name"],
        overwrite=_overwrite,
        add_extension=_add_extension,
    )

    # encode output_path
    output_path = bytes(output_path).decode("utf8")

    return output_path


def format_field_metadata(_geolayer, _driver_parameters, _recast_field_mapping):
    """
    Return field metadata for output format.

    Indeed, some geoformat field types are not necessarily compatible with the output driver
    (so they have to be recast). Also the type of fields in the output format do not always
     require the same metadata (we must therefore sort them).

    This function return a dictionary indicating for each field the type in the output format
    and the required metadata with it.

    :param _geolayer:
    :param _driver_parameters:
    :return:
    """

    # make dictionary with output format field type correspondance metadata in it
    shapefile_fields_metadata = {}
    default_field = {
        "id": {"type": "Integer"}
    }  # TODO GET shapefile_driver_function_dict
    geoformat_fields_metadata = _geolayer["metadata"].get("fields", default_field)
    for field_name in geoformat_fields_metadata:
        geoformat_field_type = geoformat_fields_metadata[field_name]["type"]
        shapefile_field_type = geoformat_field_type_to_shapefile_field_type.get(
            geoformat_field_type
        )
        shapefile_field_size = geoformat_fields_metadata[field_name].get("width", None)
        shapefile_field_decimal = geoformat_fields_metadata[field_name].get(
            "precision", None
        )
        if field_name in _recast_field_mapping:
            if _recast_field_mapping[field_name]["recast_value_to_output_type"]:
                shapefile_field_type = _recast_field_mapping[field_name][
                    "recast_value_to_output_type"
                ]
            if _recast_field_mapping[field_name]["resize_value_width"]:
                shapefile_field_size = _recast_field_mapping[field_name][
                    "resize_value_width"
                ]
            if _recast_field_mapping[field_name]["resize_value_precision"]:
                shapefile_field_decimal = _recast_field_mapping[field_name][
                    "resize_value_precision"
                ]
        # TODO big refacto her
        # TODO is it overkill ?
        shapefile_matching_field_variable_dict = {
            0: "name",
            1: "fieldType",
            2: "size",
            3: "decimal",
        }
        field_metadata_list = [
            field_name,
            shapefile_field_type,
            shapefile_field_size,
            shapefile_field_decimal,
        ]
        shapefile_field_variable = {}
        for i_metadata, field_metadata in enumerate(field_metadata_list):
            if field_metadata:
                shapefile_field_variable[
                    shapefile_matching_field_variable_dict[i_metadata]
                ] = field_metadata

        # save shapefile field metadata
        shapefile_fields_metadata[field_name] = shapefile_field_variable

    return shapefile_fields_metadata


def write_layer(
    _geolayer,
    _output_path,
    _driver_parameters,
    _output_field_metadata,
    _output_field_recast_mapping,
):
    # CREATE LAYER
    # create_layer_metadata_dict = driver_function_dict['create_layer']  # TODO DELELE
    create_layer_metadata_dict = _driver_parameters["layer_creator"]["create_layer"]
    create_layer_function = _get_function(create_layer_metadata_dict)

    # fill need parameters
    create_layer_parameters = {}
    layer_creator_need_parameter = create_layer_metadata_dict.get("need_parameters")
    if layer_creator_need_parameter:
        for need_parameter_name, key in create_layer_metadata_dict[
            "need_parameters"
        ].items():
            if key == "PATH":
                key_value = _output_path
            elif key == "OUTPUT_GEOMETRY_TYPE":
                geolayer_geometry_ref = _geolayer["metadata"].get("geometry_ref")
                if geolayer_geometry_ref:
                    geolayer_geometry_type = geolayer_geometry_ref["type"]
                    geometry_type_set = set()
                    for geometry_type in geolayer_geometry_type:
                        output_geometry_type = _driver_parameters["driver_formating"][
                            "geometry_type"
                        ][geometry_type]
                        geometry_type_set.update([output_geometry_type])
                    if len(geometry_type_set) == 1:
                        key_value = list(geometry_type_set)[0]
                    else:
                        raise Exception(geometry_type_does_not_match)
                else:
                    key_value = _driver_parameters["driver_formating"]["geometry_type"][
                        geolayer_geometry_ref
                    ]
            else:
                raise

            create_layer_parameters[need_parameter_name] = key_value
    create_layer_parameters = {
        **create_layer_metadata_dict["default_parameters"],
        **create_layer_parameters,
    }

    with create_layer_function(**create_layer_parameters) as create_layer:
        # initialize method # TODO optimize this shit (module imported / module as variable / locals() / globals())
        # field creation
        field_creator_dict = _driver_parameters["layer_creator"]["create_field"]
        # method_child_from = field_creator_dict.get('method_child_from', None)
        # # if field creation module depend to layer
        # if method_child_from:
        #     if method_child_from == 'create_layer':
        #         field_creator_dict['module'] = create_layer
        #     else:
        #         raise
        field_creator_method = _get_function(field_creator_dict, locals_var=locals())
        # write feature

        # write attributes
        create_feature_attributes_dict = _driver_parameters["layer_creator"][
            "create_feature_attributes"
        ]
        # method_child_from = field_creator_dict.get('method_child_from', None)
        # if method_child_from:
        #     if method_child_from == 'create_layer':
        #         create_feature_attributes_dict['module'] = create_layer
        #     else:
        #         raise
        create_feature_attributes_method = _get_function(
            create_feature_attributes_dict, locals_var=locals()
        )
        # write geometry

        # CREATE FIELD
        # test if there is mother class to create field
        mother_class_for_create_field = _driver_parameters["layer_creator"][
            "create_field"
        ].get("method_child_from")
        if mother_class_for_create_field:
            for field_name, shp_field_metadata in _output_field_metadata.items():
                # filed_creator_method_name = _driver_parameters["layer_creator"]["create_field"]["function_name"]
                # field_creator_method = getattr(layer, filed_creator_method_name)
                field_creator_method(**shp_field_metadata)

        # CREATE FEATURE
        # get geolayer fields metadata
        fields_metadata = _geolayer["metadata"].get("fields", None)
        for i_feat, feature in _geolayer["features"].items():

            shapefile_feature = geoformat_feature_to_shapefile_feature(
                feature=feature,
                shapefile_fields_metadata=_output_field_metadata,
                recast_field_mapping=_output_field_recast_mapping,
                shapefile_format_value=_driver_parameters["driver_formating"][
                    "format_feature_data"
                ],
                locals_var=locals(),
            )
            if shapefile_feature.get("attributes"):
                feature_shapefile_values = [
                    shapefile_feature["attributes"].get(field_name, None)
                    for field_name in fields_metadata
                ]

                # get function to write record
                # write_feature_function = driver_function_dict["create_feature"]["function"]
                # shp.record(*feature_shapefile_values)
                # create_feature_attributes_method_name = _driver_parameters['layer_creator']['create_feature_attributes']['function_name']
                # create_feature_attributes_metod_name = _driver_parameters['layer_creator']['create_feature_attributes']['function_name']

                # create_feature_attributes_method = getattr(layer, create_feature_attributes_method_name)
                create_feature_attributes_method(*feature_shapefile_values)
            else:
                create_layer.record(i_feat)

            if feature_geometry := shapefile_feature.get("geometry"):
                feature_geometry_type = feature_geometry.get("type")
                feature_geometry_coordinates = feature_geometry.get("coordinates")
                if not feature_geometry_coordinates:
                    create_layer.null()
                else:
                    if feature_geometry_type == "Point":
                        create_feature_geometry = create_layer.point
                    elif feature_geometry_type in {"LineString", "MultiLineString"}:
                        create_feature_geometry = create_layer.line
                    elif feature_geometry_type in {"Polygon", "MultiPolygon"}:
                        create_feature_geometry = create_layer.poly
                    elif feature_geometry_type == "MultiPoint":
                        create_feature_geometry = create_layer.multipoint
                    # write geometry in feature
                    create_feature_geometry(
                        **_format_coordinates_for_pyshp(geometry=feature_geometry)
                    )
            else:
                create_layer.null()


def split_geolayer_by_geometry_type(geolayer, geometry_type_mapping):
    # TODO clean
    # TODO what we do for EMPTY GeometryCollection
    (
        driver_geometry_type_matching_i_feat,
        driver_i_feat_geometry_to_filter,
    ) = _get_driver_geometry_type_matching_i_feat_and_geometry_type_filter(
        geolayer=geolayer, geometry_type_mapping=geometry_type_mapping
    )
    # driver_geometry_type_geometry_type_filter
    for (
        driver_geometry_type,
        geolayer_i_feat_and_i_geom,
    ) in driver_i_feat_geometry_to_filter.items():
        # geometry_type_filter = driver_geometry_type_geometry_type_filter[driver_geometry_type]
        # create geolayer
        output_geolayer_metadata = copy.deepcopy(geolayer["metadata"])
        output_geolayer_metadata["geometry_ref"]["type"] = {driver_geometry_type}
        output_geolayer_metadata["name"] = (
            output_geolayer_metadata["name"] + "_" + driver_geometry_type
        )
        output_geolayer = {"metadata": output_geolayer_metadata, "features": {}}
        for i, i_feat_and_i_geom in enumerate(geolayer_i_feat_and_i_geom):
            # initialize feature
            feature = {}
            i_feat = i_feat_and_i_geom["i_feat"]
            feature_geometry = i_feat_and_i_geom["feature_geometry"]
            if feature_geometry:
                feature["geometry"] = feature_geometry
            # get attributes
            feature_attributes = geolayer["features"][i_feat].get("attributes")
            if feature_attributes:
                feature["attributes"] = feature_attributes

            # put feature in geolayer
            output_geolayer["features"][i] = feature

        yield output_geolayer





def geolayer_to_shapefile(
    geolayer,
    path,
    overwrite=False,
    add_extension=False,
    driver_parameters=shapefile_driver_function_dict,
):
    # check fields metadata and identifies the fields that are to be recast
    output_field_recast_mapping = check_fields_metadata(
        _geolayer=geolayer, _driver_parameters=driver_parameters
    )
    # get adjusted field metadata
    output_fields_metadata = format_field_metadata(
        _geolayer=geolayer,
        _driver_parameters=driver_parameters,
        _recast_field_mapping=output_field_recast_mapping,
    )

    # chek geometry compatibility
    geometry_metadata = geolayer["metadata"].get("geometry_ref")
    geometry_mapping = driver_parameters["driver_formating"].get("geometry_mapping")
    if geometry_metadata and geometry_mapping:
        geolayer_list = split_geolayer_by_geometry_type(
            geolayer=geolayer, geometry_type_mapping=geometry_mapping
        )
    else:
        geolayer_list = [geolayer]

    for i_geolayer, _geolayer in enumerate(geolayer_list):
        # verify output path
        output_path = get_file_path(
            _geolayer=_geolayer,
            _path=path,
            _overwrite=overwrite,
            _add_extension=add_extension,
        )

        # write layer
        write_layer(
            _geolayer=_geolayer,
            _output_path=output_path,
            _driver_parameters=driver_parameters,
            _output_field_metadata=output_fields_metadata,
            _output_field_recast_mapping=output_field_recast_mapping,
        )


if __name__ == "__main__":
    # create test dir
    file_path_base = Path(__file__).parent.parent.parent.joinpath
    dir_test_path = file_path_base("tests/geoformat/driver/test/")
    if not dir_test_path.exists():
        dir_test_path.mkdir()

    dir_path = file_path_base("tests/geoformat/driver/test")
    # geolayer_to_shapefile(geolayer=geolayer_attributes_only, path=dir_path)
    geolayer_to_shapefile(
        geolayer=geolayer_geometry_only_all_geometries_type, path=dir_path
    )
    geolayer_to_shapefile(
        geolayer=geolayer_fr_dept_data_and_geometry_4326_precision_6, path=dir_path
    )
    geolayer_fr_dept_data_and_geometry["metadata"]["name"] = "france_data_geometry"
    geolayer_to_shapefile(
        geolayer=geolayer_fr_dept_data_and_geometry,
        path=dir_path,
        add_extension=True,
        overwrite=False,
    )
    # TODO fix suffix not necessary for polygon and multipolygon only
