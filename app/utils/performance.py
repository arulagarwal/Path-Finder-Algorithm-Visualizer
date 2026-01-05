import time
import psutil
import os


def measure_performance(func):
    def wrapper(*args, **kwargs):
        process = psutil.Process(os.getpid())
        start_time = time.time()
        start_memory = process.memory_info().rss / 1024 / 1024  # Convert to MB

        result = func(*args, **kwargs)

        end_time = time.time()
        end_memory = process.memory_info().rss / 1024 / 1024  # Convert to MB

        metrics = {
            'time': end_time - start_time,
            'memory': end_memory - start_memory
        }

        return result + (metrics,)

    return wrapper