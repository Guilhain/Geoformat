import time
import inspect


class Timer:

    def __init__(self, timer_name, parent_timer=None, time_ms=0.):
        self.name = timer_name
        self.count_call = 0

        if time_ms:
            self.time_ms = time_ms
            self.count_call += 1
        else:
            self.time_ms = 0.
        if parent_timer:
            self.parent_timer = parent_timer

        self.function_in_it = {}

    def add_child_timer(self, child_name, time_ms=0):

        child_timer = Timer(child_name, parent_timer=self.name, time_ms=time_ms)
        self.function_in_it[child_name] = child_timer

    def add_time(self, time_ms):
        self.time_ms += time_ms

    def get_child_timer(self, child_name):
        return self.function_in_it[child_name]

    def _print_function_timer(self, indent=0):
        if self.function_in_it:
            for function_timer_name, function_timer in self.function_in_it.items():
                print(function_timer._print_timer(indent=indent))
                function_timer._print_function_timer(indent=indent+1)

    def _print_timer(self, indent):
        if indent:
            indent_txt = '\t' * indent
        else:
            indent_txt = ''
        return '{}name: {}, time (ms): {}'.format(indent_txt, self.name, self.time_ms)

    def print(self):
        indent = 0
        print(self._print_timer(indent=indent))
        indent = 1
        self._print_function_timer(indent=indent)


def timeit(func):

    def timed(*args, **kw):
        ts = time.time()
        result = func(*args, **kw)
        te = time.time()
        execute_time = int((te - ts) * 1000)
        current_function_name = func.__name__

        if 'log_time' in kw:
            function_timer = kw['log_time']
            for stac in reversed(inspect.stack()):
                if stac.function not in {'timed', '<module>'}:
                    if stac.function in function_timer.function_in_it:
                        function_timer = function_timer.function_in_it[stac.function]
                    else:
                        function_timer.add_child_timer(stac.function)
                        function_timer = function_timer.get_child_timer(stac.function)

            if current_function_name in function_timer.function_in_it:
                function_timer = function_timer.get_child_timer(current_function_name)
                function_timer.add_time(execute_time)
            else:
                function_timer.add_child_timer(child_name=current_function_name, time_ms=execute_time)

        else:
            print('{current_function_name} : {execute_time} ms'.format(
                    current_function_name=current_function_name,
                    execute_time=execute_time
                )
            )
        return result

    return timed

