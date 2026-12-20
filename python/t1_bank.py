# T1 · Command: a bank account with undo (5 points)
# Run: python3 t1_bank.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE part. Every PASS line is 1 point.


# ======================= GIVEN: do NOT edit =============================
class Account:
    def __init__(self):
        self.balance = 0  # so'm


class Deposit:
    """An example command: it knows its account and the amount, it can do
    the action and undo it."""

    def __init__(self, account, amount):
        self.account = account
        self.amount = amount

    def execute(self):
        self.account.balance += self.amount

    def undo(self):
        self.account.balance -= self.amount


# ======================= YOUR CODE ======================================
class Withdraw:
    """TODO 1: Withdraw takes the amount from the account; undo gives it back."""

    def __init__(self, account, amount):  # given
        self.account = account
        self.amount = amount

    def execute(self):
        # TODO 1: take the amount away from the balance (like Deposit, but with -=).
        self.account.balance -= self.amount

    def undo(self):
        # TODO 1: give it back: add the amount to the balance again.
        self.account.balance += self.amount


class Teller:
    """The invoker: it runs commands and remembers them, so it can undo them."""

    def __init__(self):  # given
        self._history = []

    def count(self):  # given
        return len(self._history)

    def run(self, command):
        """TODO 2: run the command, then add it to the history."""
        # TODO 2: call command.execute(), then append the command to self._history.
        command.execute()
        self._history.append(command)

    def undo(self):
        """TODO 3: take the LAST command out of the history and undo it.
        Nothing in the history? Do nothing."""
        # TODO 3: if self._history is not empty: pop the last command and call its undo().
        if self._history:
            self._history.pop().undo()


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
        a = Account()
        a.balance = 100000
        Withdraw(a, 30000).execute()
        eq(70000, a.balance)
    check("1. Withdraw takes the money", t1)

    def t2():
        a = Account()
        a.balance = 100000
        w = Withdraw(a, 30000)
        w.execute()
        w.undo()
        eq(100000, a.balance)
    check("2. Withdraw.undo gives it back", t2)

    def t3():
        a = Account()
        t = Teller()
        t.run(Deposit(a, 100000))
        t.run(Withdraw(a, 40000))
        eq(60000, a.balance)
        eq(2, t.count())
    check("3. the teller runs commands and keeps them", t3)

    def t4():
        a = Account()
        t = Teller()
        t.run(Deposit(a, 100000))
        t.run(Withdraw(a, 40000))
        t.undo()
        eq(100000, a.balance)
        eq(1, t.count())
        t.undo()
        eq(0, a.balance)
        eq(0, t.count())
    check("4. undo cancels the last command only", t4)

    def t5():
        a = Account()
        t = Teller()
        t.undo()
        eq(0, a.balance)
        t.run(Deposit(a, 50000))
        t.undo()
        t.undo()
        eq(0, a.balance)
    check("5. undo with nothing to undo does nothing", t5)
    summary()


if __name__ == "__main__":
    run()
