import contextlib
import time


class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, *args):
        self.elapsed = time.perf_counter() - self.start
        print(f"Elapsed: {self.elapsed:.4f}s")


@contextlib.contextmanager
def temporary_value(obj, attr, value):
    original = getattr(obj, attr)
    setattr(obj, attr, value)
    try:
        yield original
    finally:
        setattr(obj, attr, original)


@contextlib.contextmanager
def suppress_output():
    import sys
    import io
    old_stdout = sys.stdout
    sys.stdout = io.StringIO()
    try:
        yield
    finally:
        sys.stdout = old_stdout


if __name__ == "__main__":
    with Timer() as t:
        total = sum(range(1_000_000))
    print(f"Sum: {total}, took {t.elapsed:.4f}s")
