def field_name_str(foo):

    def wrapper(field_name, *args, **kwargs):
        field_name = str(field_name)
        return foo(field_name, *args, **kwargs)

    return wrapper


def field_name_lower(foo):

    def wrapper(field_name, *args, **kwargs):
        field_name = field_name.lower()
        return foo(field_name, *args, **kwargs)

    return wrapper


def field_name_none_numeric(foo):

    def wrapper(field_name, *args, **kwargs):
        # check field_name (python type and name don't begin by number)
        if isinstance(field_name, str):
            if field_name[0].isnumeric() is True:
                raise Exception
        else:
            raise Exception

        return foo(field_name, *args, **kwargs)

    return wrapper

def format_field_name(foo):

    @field_name_none_numeric
    @field_name_lower
    @field_name_str
    def wrapper(self, field_name, *args, **kwargs):
        return foo(field_name, *args, **kwargs)

    return wrapper

@format_field_name
def _format_field_name(field_name):
    return field_name


def duplicate_field_name(foo):
    
    def wrapper(attributes):
        
        field_name_set = set()
        for field_name in attributes:
            format_field_name = _format_field_name(field_name)
            if format_field_name in field_name_set:
                raise Exception
            else:
                field_name_set.update(format_field_name)
                
        return foo(attributes)
    
    return wrapper


            