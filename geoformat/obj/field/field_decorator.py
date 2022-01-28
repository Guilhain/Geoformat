

def _geolayer_i_field_upper(foo):

    def wrapper(self, *args, **kwargs):
        foo(self, *args, **kwargs)
        self._i_field += 1

    return wrapper