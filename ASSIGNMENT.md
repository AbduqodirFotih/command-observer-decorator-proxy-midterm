# Midterm: design patterns

4 small tasks, **45 minutes, 20 points**. Pick ONE language: JavaScript, Java or Python.

| Task | Pattern | The story | You write | Points |
|---|---|---|---|---|
| T1 | Command | a bank account with undo | `Withdraw`, `Teller.run`, `Teller.undo` | 5 |
| T2 | Observer | a weather station | `subscribe`, `unsubscribe`, `setTemperature` | 5 |
| T3 | Decorator | pizza toppings | `Olives`, `Mushrooms`, `favourite()` | 5 |
| T4 | Proxy | a cache in front of a slow service | `name`, `clear`, `greet` | 5 |

Every task has 3 TODOs of 1–2 lines each, and an example above them to copy from
(`Deposit`, the two observers, `Cheese`, the real service).

## How to run the checks

**JavaScript** (Node 18 or newer)

    cd js/t1-bank
    node --test bank.test.js          # "# pass 5" = 5 points

**Java** (Java 11 or newer, no build tool)

    cd java
    java T1Bank.java                  # "Points: 5 / 5"

**Python** (Python 3.8 or newer)

    cd python
    python3 t1_bank.py                # "Points: 5 / 5"

The other tasks run the same way: `weather`, `pizza`, `students`.

## Rules

1. Edit only the **YOUR CODE** part. Do not change GIVEN or the checks: the teacher grades with his own copy of the checks.
2. **Every passed check is 1 point**, so a half-finished task still gets points. Start with the task you find easiest.
3. A check that says `TODO ...` is a part you have not written yet.
4. Your own notes and the earlier practices are allowed. No internet, no AI, no talking.

## Hand in

Send only the 4 files you edited, in a zip named `Name_Surname_Group.zip`:

- JavaScript: `bank.js`, `weather.js`, `pizza.js`, `students.js`
- Java: `T1Bank.java`, `T2Weather.java`, `T3Pizza.java`, `T4Students.java`
- Python: `t1_bank.py`, `t2_weather.py`, `t3_pizza.py`, `t4_students.py`
