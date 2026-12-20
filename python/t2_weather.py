# T2 · Observer: a weather station (5 points)
# Run: python3 t2_weather.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE part. Every PASS line is 1 point.


# ======================= GIVEN: do NOT edit =============================
# An observer is anything with update(temperature). Two kinds are given:
class PhoneDisplay:
    def __init__(self):
        self.text = "no data"

    def update(self, t):
        self.text = f"{t} C"


class HeatAlarm:
    def __init__(self):
        self.alarms = []

    def update(self, t):
        if t > 35:
            self.alarms.append(f"too hot: {t}")


# ======================= YOUR CODE ======================================
class WeatherStation:
    """The subject: it keeps a list of observers and tells all of them."""

    def __init__(self):  # given
        self._observers = []

    def subscribe(self, observer):
        """TODO 1: add the observer to the list."""
        # TODO 1: append the observer to self._observers.
        self._observers.append(observer)

    def unsubscribe(self, observer):
        """TODO 2: remove the observer from the list."""
        # TODO 2: remove the observer from self._observers.
        self._observers.remove(observer)

    def set_temperature(self, t):
        """TODO 3: a new temperature: call update(t) on every observer."""
        # TODO 3: loop over self._observers and call update(t) on each one.
        for observer in self._observers:
            observer.update(t)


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
        s = WeatherStation()
        d = PhoneDisplay()
        s.subscribe(d)
        s.set_temperature(24)
        eq("24 C", d.text)
    check("1. a display gets the temperature", t1)

    def t2():
        s = WeatherStation()
        d1, d2 = PhoneDisplay(), PhoneDisplay()
        s.subscribe(d1)
        s.subscribe(d2)
        s.set_temperature(18)
        eq("18 C", d1.text)
        eq("18 C", d2.text)
    check("2. every observer gets it", t2)

    def t3():
        s = WeatherStation()
        d = PhoneDisplay()
        s.subscribe(d)
        s.set_temperature(20)
        s.unsubscribe(d)
        s.set_temperature(30)
        eq("20 C", d.text)
    check("3. after unsubscribe, no more updates", t3)

    def t4():
        s = WeatherStation()
        s.set_temperature(10)
        d = PhoneDisplay()
        s.subscribe(d)
        eq("no data", d.text)
        s.set_temperature(12)
        eq("12 C", d.text)
    check("4. a new observer gets only later temperatures", t4)

    def t5():
        s = WeatherStation()
        alarm = HeatAlarm()
        s.subscribe(alarm)
        for t in [30, 38, 36]:
            s.set_temperature(t)
        eq(["too hot: 38", "too hot: 36"], alarm.alarms)
    check("5. a different kind of observer works too", t5)
    summary()


if __name__ == "__main__":
    run()
