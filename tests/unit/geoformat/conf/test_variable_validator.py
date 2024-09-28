import pytest

from tests.data.geometries import POINT_WKB_BIG_ENDIAN
from geoformat.conf.variable_validator import VariableValidator

class TestVariableValidator:

    @pytest.mark.parametrize(
        "var,allow_none_value,expected_result",
        [
            (None, True, False),
            (None, False, AssertionError),
            (5, True, True),
            (5, False, True),
            ("string", True, True),
            ("string", False, True),
        ],
    )
    def test_validate_not_none(self, var, allow_none_value, expected_result):
        if expected_result is AssertionError:
            with pytest.raises(AssertionError) as exc_info:
                VariableValidator.validate_not_none(
                    var=var, var_name="test_var", allow_none_value=allow_none_value
                )
            assert str(exc_info.value) == "test_var cannot be None"
        else:
            result = VariableValidator.validate_not_none(
                var=var, var_name="test_var", allow_none_value=allow_none_value
            )
            assert result == expected_result

    # Tests for validate_number_is_positive

    @pytest.mark.parametrize("var", [5, 0, 3.14])
    def test_validate_number_is_positive_valid(self, var):
        VariableValidator.validate_number_is_positive(var=var, var_name="test_var")

    @pytest.mark.parametrize("var", [-1, -0.5])
    def test_validate_number_is_positive_negative(self, var):
        with pytest.raises(AssertionError) as exc_info:
            VariableValidator.validate_number_is_positive(var=var, var_name="test_var")
        assert str(exc_info.value) == "test_var cannot be negative"

    @pytest.mark.parametrize(
        "var,allow_none_value,expected_exception,expected_message",
        [
            (None, True, None, None),
            (None, False, AssertionError, "test_var cannot be None"),
        ],
    )
    def test_validate_number_is_positive_none_handling(
        self, var, allow_none_value, expected_exception, expected_message
    ):
        if expected_exception:
            with pytest.raises(expected_exception) as exc_info:
                VariableValidator.validate_number_is_positive(
                    var=var, var_name="test_var", allow_none_value=allow_none_value
                )
            assert str(exc_info.value) == expected_message
        else:
            VariableValidator.validate_number_is_positive(
                var=var, var_name="test_var", allow_none_value=allow_none_value
            )

    @pytest.mark.parametrize("var", ["abc", [], {}, b'885', POINT_WKB_BIG_ENDIAN])
    def test_validate_number_is_positive_invalid_type(self, var):
        with pytest.raises(TypeError):
            VariableValidator.validate_number_is_positive(var=var, var_name="test_var")

    # Tests for validate_float_or_int_value

    @pytest.mark.parametrize("var", [5, 3.14, True])
    def test_validate_float_or_int_value_valid(self, var):
        VariableValidator.validate_float_or_int_value(var=var, var_name="test_var")

    @pytest.mark.parametrize(
        "var,allow_none_value,expected_exception,expected_message",
        [
            (None, True, None, None),
            (None, False, AssertionError, "test_var cannot be None"),
        ],
    )
    def test_validate_float_or_int_value_none_handling(
        self, var, allow_none_value, expected_exception, expected_message
    ):
        if expected_exception:
            with pytest.raises(expected_exception) as exc_info:
                VariableValidator.validate_float_or_int_value(
                    var=var, var_name="test_var", allow_none_value=allow_none_value
                )
            assert str(exc_info.value) == expected_message
        else:
            VariableValidator.validate_float_or_int_value(
                var=var, var_name="test_var", allow_none_value=allow_none_value
            )

    @pytest.mark.parametrize("var", ["abc", [], {}, POINT_WKB_BIG_ENDIAN])
    def test_validate_float_or_int_value_invalid_type(self, var):
        with pytest.raises(AssertionError) as exc_info:
            VariableValidator.validate_float_or_int_value(var=var, var_name="test_var")
        assert str(exc_info.value) == "test_var must be integer or float"

    # Tests for validate_int_value

    @pytest.mark.parametrize("var", [5, True, -9])
    def test_validate_int_value_valid(self, var):
        VariableValidator.validate_int_value(var=var, var_name="test_var")

    @pytest.mark.parametrize(
        "var,allow_none_value,expected_exception,expected_message",
        [
            (None, True, None, None),
            (None, False, AssertionError, "test_var cannot be None"),
        ],
    )
    def test_validate_int_value_none_handling(
        self, var, allow_none_value, expected_exception, expected_message
    ):
        if expected_exception:
            with pytest.raises(expected_exception) as exc_info:
                VariableValidator.validate_int_value(
                    var=var, var_name="test_var", allow_none_value=allow_none_value
                )
            assert str(exc_info.value) == expected_message
        else:
            VariableValidator.validate_int_value(
                var=var, var_name="test_var", allow_none_value=allow_none_value
            )

    @pytest.mark.parametrize("var", [3.14, "abc", [], {}, POINT_WKB_BIG_ENDIAN])
    def test_validate_int_value_invalid_type(self, var):
        with pytest.raises(AssertionError) as exc_info:
            VariableValidator.validate_int_value(var=var, var_name="test_var")
        assert str(exc_info.value) == "test_var must be integer"

    # Tests for validate_bbox

    @pytest.mark.parametrize(
        "var",
        [
            [0, 0, 10, 10],
            (0, 0, 10, 10),
        ],
    )
    def test_validate_bbox_valid(self, var):
        VariableValidator.validate_bbox(var=var, var_name="test_bbox")

    @pytest.mark.parametrize("var", ["not a bbox", 123, None, POINT_WKB_BIG_ENDIAN])
    def test_validate_bbox_invalid_type(self, var):
        with pytest.raises(AssertionError) as exc_info:
            VariableValidator.validate_bbox(var=var, var_name="test_bbox")
        assert str(exc_info.value) == "test_bbox must be a list or a tuple"

    @pytest.mark.parametrize(
        "var",
        [
            [0, 0, 10],  # Too few coordinates
            [0, 0, 10, 10, 20],  # Too many coordinates
        ],
    )
    def test_validate_bbox_invalid_length(self, var):
        with pytest.raises(AssertionError) as exc_info:
            VariableValidator.validate_bbox(var=var, var_name="test_bbox")
        assert str(exc_info.value) == "A bbox must contains 4 coordinates"

    @pytest.mark.parametrize(
        "var,coordinate_index,expected_message",
        [
            ([0, 0, "10", 10], 2, f"test_bbox_coordinate must be integer or float"),
            ([0, None, 10, 10], 1, f"test_bbox_coordinate cannot be None"),
            (["0", 0, 10, 10], 0, f"test_bbox_coordinate must be integer or float"),
        ],
    )
    def test_validate_bbox_invalid_coordinate_type(self, var, coordinate_index, expected_message):
        with pytest.raises(AssertionError) as exc_info:
            VariableValidator.validate_bbox(var=var, var_name="test_bbox")
        assert (
            str(exc_info.value) == expected_message
        )

    @pytest.mark.parametrize(
        "var,expected_message",
        [
            ([10, 0, 5, 10], "x min value must be inferior or equal than x max value"),
            ([0, 10, 5, 5], "y min value must be inferior or equal than y max value"),
        ],
    )
    def test_validate_bbox_invalid_min_max(self, var, expected_message):
        with pytest.raises(AssertionError) as exc_info:
            VariableValidator.validate_bbox(var=var, var_name="test_bbox")
        assert str(exc_info.value) == expected_message

    @pytest.mark.parametrize(
        "var,allow_no_area_bbox,should_raise",
        [
            ([0, 0, 0, 0], False, True),
            ([0, 0, 0, 0], True, False),
            ([0, 0, 10, 10], False, False),
        ],
    )
    def test_validate_bbox_zero_area(
        self, var, allow_no_area_bbox, should_raise
    ):
        if should_raise:
            with pytest.raises(AssertionError) as exc_info:
                VariableValidator.validate_bbox(
                    var=var, var_name="test_bbox", allow_no_area_bbox=allow_no_area_bbox
                )
            assert str(exc_info.value) == "A bbox must have an area"
        else:
            VariableValidator.validate_bbox(
                var=var, var_name="test_bbox", allow_no_area_bbox=allow_no_area_bbox
            )
