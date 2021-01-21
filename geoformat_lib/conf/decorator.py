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

