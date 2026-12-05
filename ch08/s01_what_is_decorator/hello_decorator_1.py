import functools

def info(func):
    @functools.wraps(func)
    def wrapper(*args):
        print(f"function name : {func.__name__}")
        print(f"function name : {func.__doc__}")
        return func(*args)
    return wrapper

@info
def doubler(number):
	"""Doubles the number passed to it"""
	return number ** 2
	
print(doubler(4))
print(doubler.__name__)