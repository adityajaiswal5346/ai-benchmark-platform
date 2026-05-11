import time
import psutil

def measure_latency(func):
    start = time.time()
    result = func()
    end = time.time()

    return result, round(end - start, 2)

def get_ram_usage():
    return round(psutil.virtual_memory().used / (1024 ** 3), 2)