class VariableValidator:
    """
    A utility class for validating input variables.
    """
    DEFAULT_VAR_NAME = "var"

    @classmethod
    def validate_not_none(cls, var, var_name=DEFAULT_VAR_NAME, allow_none_value=False):
        """
        Validates that the given variable is not None. If `allow_none_value` is True and
        the variable is None, the method returns False and skips further validation.
        Otherwise, it raises an AssertionError if the variable is None.

        Args:
            var: The variable to validate.
            var_name (str): The name of the variable (for error messages).
            allow_none_value (bool): Flag to allow None values. Default is False.

        Returns:
            bool: False if `var` is None and `allow_none_value` is True, True otherwise.

        Raises:
            AssertionError: If `var` is None and `allow_none_value` is False.
        """
        if allow_none_value is True and var is None:
            return False  # Stop further validation
        assert var is not None, f"{var_name} cannot be None"
        return True

    @classmethod
    def validate_number_is_positive(cls, var, var_name=DEFAULT_VAR_NAME, allow_none_value=False):
        """
        Validates that the given variable is a non-negative number (int or float). If
        `allow_none_value` is True and the variable is None, the method does not perform
        further validation. Otherwise, it raises an AssertionError if the variable is negative
        or None.

        Args:
            var: The variable to validate.
            var_name (str): The name of the variable (for error messages).
            allow_none_value (bool): Flag to allow None values. Default is False.

        Raises:
            AssertionError: If `var` is negative or None (unless `allow_none_value` is True).
        """
        if not cls.validate_not_none(var, var_name, allow_none_value):
            return
        assert var >= 0, f"{var_name} cannot be negative"

    @classmethod
    def validate_float_or_int_value(cls, var, var_name=DEFAULT_VAR_NAME, allow_none_value=False):
        """
        Validates that the given variable is either an integer or a float. If `allow_none_value`
        is True and the variable is None, the method skips further validation. Otherwise,
        it raises an AssertionError if the variable is neither an int nor a float.

        Args:
            var: The variable to validate.
            var_name (str): The name of the variable (for error messages).
            allow_none_value (bool): Flag to allow None values. Default is False.

        Raises:
            AssertionError: If `var` is not an int or float (unless `allow_none_value` is True).
        """
        if not cls.validate_not_none(var, var_name, allow_none_value):
            return
        assert isinstance(var, (int, float)), f"{var_name} must be integer or float"

    @classmethod
    def validate_int_value(cls, var, var_name=DEFAULT_VAR_NAME, allow_none_value=False):
        """
        Validates that the given variable is an integer. If `allow_none_value` is True and
        the variable is None, the method skips further validation. Otherwise, it raises an
        AssertionError if the variable is not an integer.

        Args:
            var: The variable to validate.
            var_name (str): The name of the variable (for error messages).
            allow_none_value (bool): Flag to allow None values. Default is False.

        Raises:
            AssertionError: If `var` is not an integer (unless `allow_none_value` is True).
        """
        if not cls.validate_not_none(var, var_name, allow_none_value):
            return
        assert isinstance(var, int), f"{var_name} must be integer"

    @classmethod
    def validate_bbox(cls, var, var_name=DEFAULT_VAR_NAME, allow_no_area_bbox=False):
        """
        Validates that the given variable is a bounding box (bbox), represented as a list or
        tuple with exactly 4 integer or float coordinates. The coordinates are expected to be
        in the order (x_min, y_min, x_max, y_max). It also ensures that x_min <= x_max and
        y_min <= y_max. If `allow_no_area_bbox` is False, the bbox must define a non-zero area.

        Args:
            var: The bbox variable to validate (list or tuple of 4 numbers).
            var_name (str): The name of the variable (for error messages).
            allow_no_area_bbox (bool): Flag to allow bboxes with zero area. Default is False.

        Raises:
            AssertionError: If `var` is not a list or tuple, if it doesn't have 4 coordinates,
                            if the coordinates are not int or float, if the min values are
                            greater than the max values, or if the bbox has zero area when
                            `allow_no_area_bbox` is False.
        """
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
