import time

# https://medium.com/pythonhive/python-decorator-to-measure-the-execution-time-of-methods-fa04cb6bb36d
def measure_time(func):
    def time_it(*args, **kwargs):
        time_started = time.time()
        result = func(*args, **kwargs)
        time_elapsed = time.time()
        print("{execute} running time is {sec} seconds.".format(
            execute=func.__name__,
            sec=round(time_elapsed - time_started, 4)
        ))
        return result

    return time_it


def timeit(func):

    def timed(*args, **kw):
        ts = time.time()
        result = func(*args, **kw)
        te = time.time()
        execute_time = int((te - ts) * 1000)
        if 'log_time' in kw:
            name = kw.get('log_name', func.__name__)
            if name in kw['log_time']:
                print('add', execute_time)
                kw['log_time'][name] += execute_time
            else:
                kw['log_time'][name] = execute_time
        else:
            print('%r  %2.2f ms' % (func.__name__, execute_time))
        return result

    return timed
