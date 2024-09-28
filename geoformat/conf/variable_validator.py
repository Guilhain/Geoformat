class VariableValidator:
    DEFAULT_VAR_NAME = "var"

    @classmethod
    def validate_not_none(cls, var, var_name=DEFAULT_VAR_NAME, allow_none_value=False):
        if allow_none_value and var is None:
            return False  # Stop further validation
        assert var is not None, f"{var_name} cannot be None"
        return True

    @classmethod
    def validate_number_is_positive(cls, var, var_name=DEFAULT_VAR_NAME, allow_none_value=False):
        if not cls.validate_not_none(var, var_name, allow_none_value):
            return
        assert var >= 0, f"{var_name} cannot be negative"

    @classmethod
    def validate_float_or_int_value(cls, var, var_name=DEFAULT_VAR_NAME, allow_none_value=False):
        if not cls.validate_not_none(var, var_name, allow_none_value):
            return
        assert isinstance(var, (int, float)), f"{var_name} must be integer or float"

    @classmethod
    def validate_int_value(cls, var, var_name=DEFAULT_VAR_NAME, allow_none_value=False):
        if not cls.validate_not_none(var, var_name, allow_none_value):
            return
        assert isinstance(var, int), f"{var_name} must be integer"

    @classmethod
    def validate_bbox(cls, var, var_name=DEFAULT_VAR_NAME, allow_no_area_bbox=False):
        assert isinstance(var, (list, tuple)), f"{var_name} must be a list or a tuple"
        assert len(var) == 4, "A bbox must contains 4 coordinates"
        for coordinate in var:
            cls.validate_float_or_int_value(
                var=coordinate,
                var_name=f"{var_name}_coordinate",
                allow_none_value=False,
            )
        assert var[0] <= var[2], "x min value must be inferior or equal than x max value"
        assert var[1] <= var[3], "y min value must be inferior or equal than y max value"
        if not allow_no_area_bbox:
            assert (var[0], var[1]) != (var[2], var[3]), "A bbox must have an area"


if __name__ == '__main__':
    print(VariableValidator.validate_float_or_int_value(var="pouet"))