import pprint


def _format_time(time_value, time_unit=None, round_value=None):

    if time_unit is None:
        time_factor = 1
    else:
        time_factor = time_unit_factor[time_unit]

    format_time = time_value * time_factor

    if round_value is not None:
        format_time = round(format_time, round_value)

    return format_time

class Timer:

    def __init__(self, timer_name):
        self.name = timer_name
        self.time_ms = 0
        self.count_call = 0
        self.function_in_it = {}
        self.decorator_time = 0

    def add_decorator_time(self, execute_time):
        self.decorator_time += execute_time

    def add_child_timer(self, child_timer_object):
        self.function_in_it[child_timer_object.name] = child_timer_object

    def add_time(self, execute_time):
        self.time_ms += execute_time
        self.count_call += 1

    def minus_time(self, execute_time):
        self.time_ms -= execute_time

    def get_children_name(self):
        return self.function_in_it.keys()

    def get_child_timer(self, child_name):
        if child_name in self.function_in_it:
            return self.function_in_it[child_name]
        else:
            raise Exception("This is not a child of {}".format(self.name))

    def _print_function_timer(self, indent=0, time_unit='ms'):
        if self.function_in_it:
            for function_timer_name, function_timer in self.function_in_it.items():
                function_timer._print_function_timer(indent=indent+1, time_unit=time_unit)

    def _print_timer(self, indent, time_unit='ms', round_value=3):
        if indent:
            indent_txt = '\t' * indent
        else:
            indent_txt = ''

        str_return = '{indent_txt}{function_name}:'.format(
            indent_txt=indent_txt,
            function_name=self.name
        )
        if self.count_call:
            format_time = round(self.time_ms * time_unit_factor[time_unit], round_value)
            str_return = '{str_return}time ({time_unit}): {time}, nb call: {nb_call}, time by call, {time_call}'.format(
                str_return=str_return,
                time=format_time,
                time_unit=time_unit,
                nb_call=self.count_call,
                time_call=round(format_time/self.count_call, round_value)
            )

        # add decorator time
        decorator_time = round(self.decorator_time* time_unit_factor[time_unit], round_value)
        str_return += ', decorator time: {decorator_time}'.format(decorator_time=decorator_time)
        return str_return



    def _get_feature(self, indent=0, time_unit='ms', round_value=3):

        if indent:
            indent_txt = '\t' * indent
        else:
            indent_txt = ''

        feature = {"attributes": {'function_name': '{indent_txt}{name}'.format(indent_txt=indent_txt.expandtabs(), name=self.name)}}
        if self.count_call:
            format_time_field_name = 'time_{time_unit}'.format(time_unit=time_unit)
            time_value = _format_time(time_value=self.time_ms, time_unit=time_unit, round_value=round_value)
            feature['attributes'][format_time_field_name] = time_value
            feature['attributes']['count_call'] = self.count_call
            feature['attributes']['mean_time_by_call'] = _format_time(time_value=time_value/self.count_call, round_value=round_value)
            feature['attributes']['decorator_time'] = _format_time(time_value=self.decorator_time, time_unit=time_unit, round_value=round_value)

        return feature

    def _get_features(self, indent=0, time_unit='ms'):
        if self.function_in_it:
            for function_timer_name, function_timer in self.function_in_it.items():
                yield function_timer._get_feature(indent=indent, time_unit=time_unit)
                for feature in function_timer._get_features(indent=indent+1, time_unit=time_unit):
                    yield feature

    def _get_real_time(self, function_dict=None, function_path=None, time_unit=None, round_value=2):
        """
        Create
        :param function_dict:
        :param function_path:
        :return:
        """

        if function_dict is None:
            function_dict = {}
        if function_path is None:
            function_path = []

        # function_path.append(self.name)
        function_dict[tuple(function_path + [self.name])] = {'decorator_time':  self.decorator_time}
        # _format_time(time_value=self.decorator_time, time_unit=time_unit, round_value=round_value)

        if self.function_in_it:
            function_path = function_path + [self.name]
            for child_name, child in self.function_in_it.items():
                child_function_dict = child._get_real_time(function_path=function_path)
                for key, value in child_function_dict.items():
                    function_dict[key] = value

        return function_dict


        # if self.function_in_it:
        #     for child_name, child in self.function_in_it.items():
        #         function_dict, function_path = child._get_real_time(function_dict=function_dict, function_path=function_path)
        # else:
        #     return function_dict, function_path


    def print(self, time_unit='ms'):


        indent = 0
        features_list = [self._get_feature(indent=indent, time_unit=time_unit)]
        indent =1
        features_list += [feature for feature in self._get_features(indent, time_unit=time_unit)]
        from geoformat_lib.conversion.feature_conversion import feature_list_to_geolayer
        from geoformat_lib.explore_data.print_data import print_features_data_table
        print(print_features_data_table(geolayer=feature_list_to_geolayer(features_list, geolayer_name='timer')))

        function_dict = self._get_real_time(time_unit='s', round_value=3)
        pprint.pprint(function_dict)



time_unit_factor = {
    'h': 1/3600,
    "min": 1/60,
    "s": 1,
    "ms": 1000
}