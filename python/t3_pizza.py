# T3 · Decorator: pizza toppings (5 points)
# Run: python3 t3_pizza.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE part. Every PASS line is 1 point.


# ======================= GIVEN: do NOT edit =============================
# Every pizza has cost() in so'm and description().
class Margherita:
    def cost(self):
        return 50000

    def description(self):
        return "margherita"


class Cheese:
    """An example decorator: it wraps another pizza and adds its own part."""

    def __init__(self, inner):
        self.inner = inner

    def cost(self):
        return self.inner.cost() + 8000

    def description(self):
        return self.inner.description() + " + cheese"


# ======================= YOUR CODE ======================================
class Olives:
    """TODO 1: Olives adds 5 000 so'm and " + olives". Copy the shape of Cheese."""

    def __init__(self, inner):  # given
        self.inner = inner

    def cost(self):
        # TODO 1: the inner pizza's cost + 5000 (look at Cheese).
        return self.inner.cost() + 5000

    def description(self):
        # TODO 1: the inner pizza's description + " + olives".
        return self.inner.description() + " + olives"


class Mushrooms:
    """TODO 2: Mushrooms adds 7 000 so'm and " + mushrooms"."""

    def __init__(self, inner):  # given
        self.inner = inner

    def cost(self):
        # TODO 2: the inner pizza's cost + 7000.
        return self.inner.cost() + 7000

    def description(self):
        # TODO 2: the inner pizza's description + " + mushrooms".
        return self.inner.description() + " + mushrooms"


def favourite():
    """TODO 3: our favourite pizza is margherita + cheese + olives.
    Build it by wrapping: start with Margherita(), wrap it in Cheese,
    then wrap that in Olives."""
    # TODO 3: wrap: Margherita() inside Cheese(...) inside Olives(...), and return it.
    return Olives(Cheese(Margherita()))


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
        p = Olives(Margherita())
        eq(55000, p.cost())
        eq("margherita + olives", p.description())
    check("1. Olives adds 5 000 and its name", t1)

    def t2():
        p = Mushrooms(Margherita())
        eq(57000, p.cost())
        eq("margherita + mushrooms", p.description())
    check("2. Mushrooms adds 7 000 and its name", t2)

    def t3():
        p = Mushrooms(Olives(Cheese(Margherita())))
        eq(70000, p.cost())
        eq("margherita + cheese + olives + mushrooms", p.description())
    check("3. toppings stack", t3)

    def t4():
        p = Olives(Olives(Margherita()))
        eq(60000, p.cost())
        eq("margherita + olives + olives", p.description())
    check("4. double olives", t4)

    def t5():
        p = favourite()
        eq(63000, p.cost())
        eq("margherita + cheese + olives", p.description())
    check("5. favourite(): margherita + cheese + olives", t5)
    summary()


if __name__ == "__main__":
    run()
