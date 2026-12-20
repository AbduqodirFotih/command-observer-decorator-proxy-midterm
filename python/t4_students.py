# T4 · Proxy: a cache in front of a slow service (5 points)
# Run: python3 t4_students.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE part. Every PASS line is 1 point.


# ======================= GIVEN: do NOT edit =============================
class StudentsApi:
    """The real service. Every call is a slow request to the university
    server, so we count them."""

    def __init__(self):
        self.calls = 0

    def name(self, student_id):
        self.calls += 1
        return {101: "Ali", 102: "Malika", 103: "Jasur"}[student_id]


# ======================= YOUR CODE ======================================
class CachedStudents:
    """The proxy: the SAME name(id) method. It asks the real service once
    per id and then answers from memory."""

    def __init__(self, api):  # given
        self.api = api
        self._cache = {}  # id -> name

    def name(self, student_id):
        """TODO 1: in the cache? Return it. Otherwise ask self.api, keep the
        answer in the cache, return it."""
        # TODO 1: if the id is not in self._cache: ask self.api.name(student_id)
        # and keep the answer in self._cache. Then return the name from the cache.
        if student_id not in self._cache:
            self._cache[student_id] = self.api.name(student_id)
        return self._cache[student_id]

    def clear(self):
        """TODO 2: forget everything, so the next name() asks the service again."""
        # TODO 2: empty self._cache.
        self._cache.clear()

    def greet(self, student_id):
        """TODO 3: return "Hello, <name>!". Get the name with self.name(student_id)."""
        # TODO 3: return f"Hello, {...}!", with the name from self.name(student_id).
        return f"Hello, {self.name(student_id)}!"


# ======================= CHECKS: do NOT edit ============================
_count = {"pass": 0, "fail": 0}


def eq(expected, actual):
    if expected != actual:
        raise AssertionError(f"expected <{expected!r}> but got <{actual!r}>")


def check(name, fn):
    try:
        fn()
        _count["pass"] += 1
        print(f"PASS  {name}")
    except NotImplementedError as e:
        _count["fail"] += 1
        print(f"FAIL  {name}  -> {e}")
    except Exception as e:
        _count["fail"] += 1
        print(f"FAIL  {name}  -> {type(e).__name__}: {e}")


def summary():
    print()
    print(f"{_count['pass']} passed, {_count['fail']} failed. Points: {_count['pass']} / 5")


def run():
    def t1():
        s = CachedStudents(StudentsApi())
        eq("Ali", s.name(101))
        eq("Malika", s.name(102))
    check("1. the same answer as the real service", t1)

    def t2():
        api = StudentsApi()
        s = CachedStudents(api)
        s.name(101)
        s.name(101)
        eq(1, api.calls)
    check("2. asked twice: the service is called once", t2)

    def t3():
        api = StudentsApi()
        s = CachedStudents(api)
        for i in [101, 102, 101, 102, 103]:
            s.name(i)
        eq(3, api.calls)
    check("3. every id is cached on its own", t3)

    def t4():
        api = StudentsApi()
        s = CachedStudents(api)
        s.name(101)
        s.clear()
        s.name(101)
        eq(2, api.calls)
    check("4. clear() makes it ask again", t4)

    def t5():
        api = StudentsApi()
        s = CachedStudents(api)
        eq("Hello, Jasur!", s.greet(103))
        s.greet(103)
        s.greet(103)
        eq(1, api.calls)
    check("5. greet uses the cache", t5)
    summary()


if __name__ == "__main__":
    run()
