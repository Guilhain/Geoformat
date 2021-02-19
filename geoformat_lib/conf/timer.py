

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
            format_time = round(self.time_ms * time_unit_factor[time_unit], round_value)
            feature['attributes'][format_time_field_name] = format_time
            feature['attributes']['count_call'] = self.count_call
            feature['attributes']['mean_time_by_call'] = round(format_time/self.count_call, round_value)
            feature['attributes']['decorator_time'] = round(self.decorator_time* time_unit_factor[time_unit], round_value)

        return feature

    def _get_features(self, indent=0, time_unit='ms'):
        if self.function_in_it:
            for function_timer_name, function_timer in self.function_in_it.items():
                yield function_timer._get_feature(indent=indent, time_unit=time_unit)
                for feature in function_timer._get_features(indent=indent+1, time_unit=time_unit):
                    yield feature

    def _get_real_time(self, function_dict={}, function_path=[]):



        if self.function_in_it:
            function_dict[self.name] = {'decorator_time': self.decorator_time, 'path': list(function_path)}
            function_path.append(self.name)
            for child_name, child in self.function_in_it.items():
                for
        # we
        else:
            yield self.name, self.decorator_time




    def print(self, time_unit='ms'):
        # indent = 0
        # print(self._print_timer(indent=indent, time_unit=time_unit))
        # indent = 1
        # self._print_function_timer(indent=indent, time_unit=time_unit)

        # get time


        indent = 0
        features_list = [self._get_feature(indent=indent, time_unit=time_unit)]
        indent =1
        features_list += [feature for feature in self._get_features(indent, time_unit=time_unit)]

        return features_list


time_unit_factor = {"s": 1, "ms": 1000}