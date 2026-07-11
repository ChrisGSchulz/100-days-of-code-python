# 100 Days of Code — Days 2–6 Cheatsheet

---

## Day 2: Tip Calculator — Data Types & Conversion

**Core concept:** `input()` **always** returns a string, no matter what the user types.

```python
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip? "))
people = int(input("How many people? "))
```

- **Why conversion matters:** without it, `"50" + "10"` becomes `"5010"` (string concatenation), not `60` (math). Always wrap numeric input in `int()` or `float()`.
- **Formula gotcha:** `bill * tip_amount / people` only calculates the *tip*, not the total. Need `bill * (1 + tip_amount) / people`.
- **Formatting decimals:** `f"{value:.2f}"` — the `:.2f` goes **inside** the `{}`, right after the variable name. Rounds/displays to 2 decimal places.
  - `round(value, 2)` is the alternative — but it changes the *stored* value, while `:.2f` only changes *display*. `:.2f` is safer if you need the precise value later for more math.

---

## Day 3: Treasure Island / Rollercoaster — Conditionals & Logic

- **`and`** — both conditions must be true.
- **`or`** — only one condition needs to be true.
- **`if / elif / else` ordering matters when conditions overlap.** Classic example: FizzBuzz.
  ```python
  if number % 3 == 0 and number % 5 == 0:   # must come FIRST — most specific
      print("FizzBuzz")
  elif number % 3 == 0:
      print("Fizz")
  elif number % 5 == 0:
      print("Buzz")
  ```
  If the multiples-of-15 check isn't first, it never gets reached (Fizz or Buzz claims it first).
- **Redundant conditions:** once you're inside an `elif`, earlier conditions are already known false.
  ```python
  if age < 12:
      ...
  elif age <= 18:      # no need for "age >= 12 and age <= 18" — that's already guaranteed
      ...
  ```
- **Nesting height/age/photo checks:** outer condition (e.g., height) should gate whether inner checks (age, photo) even run.

---

## Day 4: Rock Paper Scissors — Lists, Randomness, Modulo Trick

```python
import random
options = ["rock", "paper", "scissors"]
computer_choice = random.choice(options)      # picks ONE random item from a list
computer_int = random.randint(0, 2)           # picks a random INTEGER (inclusive both ends)
```

- **`.lower()`** handles case-insensitive input: `input("...").lower()`
- **`.strip()`** removes leading/trailing whitespace (fixes bugs like `"rock "` not matching `"rock"`). Chain both: `.lower().strip()`
- **`.index(value)`** — find the *position* of a value in a list: `["rock","paper","scissors"].index("paper")` → `1`
- **`list[index]`** — the reverse: get the *value* at a position: `["rock","paper","scissors"][1]` → `"paper"`
  - Parentheses `()` = calling a function/method. Square brackets `[]` = indexing into a list. Don't mix them up.
- **The modulo win/lose/tie trick:**
  ```python
  result = (user_int - computer_int) % 3
  # 0 = tie, 1 = user wins, 2 = user loses
  ```
  Replaces 6 hardcoded win/lose comparisons with one line. Works because rock/paper/scissors relationships cycle mod 3.

---

## Day 5: Password Generator — Loops, Lists, Strings

- **`for _ in range(n):`** — repeat an action exactly `n` times (when you don't need to loop over an existing list, just need a *count*).
  ```python
  for letter in range(nr_letters):
      password.append(random.choice(letters))
  ```
  - Careful: don't reuse an existing list's name (e.g. `letters`) as your loop variable — it'll get overwritten.
- **`list.append(item)`** — adds one item to the end of a list.
- **`random.shuffle(my_list)`** — shuffles a list **in place** (no return value; don't do `x = random.shuffle(list)`).
- **`"".join(my_list)`** — combines a list of characters into a single string. The `""` is what's *called*; the list goes *inside* the parentheses.
  ```python
  print("".join(password_list))   # ['a','b','c'] → "abc"
  ```
- **`range()` is exclusive of the stop value:** `range(1, 101)` → 1 through 100. `range(6)` → 0 through 5 (6 total numbers).

---

## Day 6: Functions & While Loops (Reeborg's World)

### Functions
- **Why use them:** (1) readability, (2) maintainability — fix a bug once, not everywhere it's duplicated, (3) efficiency — avoids storing duplicate instructions in memory.
- Defining and calling:
  ```python
  def jump_hurdle():
      move()
      turn_left()
      ...
  jump_hurdle()   # call it as many times as needed
  ```
- A `for` loop can replace repeated manual function calls: `for step in range(6): jump_hurdle()`

### While Loops
- **`while condition:`** repeats *as long as* the condition stays true — re-checked every single pass, not just once.
- **`not`** negates True/False (Python doesn't use `!` like some other languages). `!=` is only for comparing two values.
- **Key while-loop guarantee:** once a `while` loop exits, its condition is now known to be **false** (or, if using `not`, the underlying condition is **true**). Re-checking it immediately after with an `if` is redundant.
  ```python
  while wall_on_right():
      move()
  turn_right()   # no need for "if not wall_on_right()" here — already guaranteed
  ```

### Order of Conditions — When It Matters vs. Doesn't
- **Doesn't matter** when two conditions are **mutually exclusive** (can never both be true at once) — e.g. `wall_in_front()` vs. `front_is_clear()`. Check them in either order; no competition.
- **Matters** when conditions **can overlap** — e.g. `right_is_clear()` and `front_is_clear()` can both be true at a corner. In an `if/elif/else` chain, whichever is checked first "wins." For wall-following, `right_is_clear()` must be checked first to maintain the "hug the right wall" strategy.

### Checking the Goal Frequently
- The more often you re-check a stopping condition (like `at_goal()`), the less defensive/extra code you need elsewhere.
- **Overshoot bug:** if `jump_hurdle()` or a nested `while` runs multiple actions before `at_goal()` is re-checked, the robot can run past the goal. Solution: check `at_goal()` after *every single action*, not after a whole batch.
- Elegant maze-following pattern (checks once per action, avoids overshoot):
  ```python
  while not at_goal():
      if right_is_clear():
          turn_right()
          move()
      elif front_is_clear():
          move()
      else:
          turn_left()
  ```

### Preconditions vs. Patching Symptoms — the Big Lesson
- **Patching symptoms:** adding more reactive `if` checks/branches to handle edge cases as they come up, making the core logic more complicated.
- **Establishing preconditions:** adding a small setup step *before* the main logic runs, that guarantees a needed assumption is true from the start — keeping the core algorithm simple.
- Example: before wall-following, force the robot to find a wall first:
  ```python
  while front_is_clear():
      move()
  turn_left()
  # NOW the main wall-following while loop can safely assume a wall exists on the right
  while not at_goal():
      ...
  ```
- **General principle:** if an algorithm only works correctly under certain starting conditions, it's often cleaner to force those conditions to be true up front, rather than complicating the algorithm to handle every possible starting state reactively.

---

## Git / GitHub Workflow Notes
- Renaming a tracked file (e.g. `task.py` → `task_V1.py`) is safe — Git detects renames and preserves history, as long as you commit **after**.
- In PyCharm's rename dialog, uncheck "Search for references" / "Search in comments and strings" for simple standalone script renames — prevents irrelevant project-wide false-positive matches.
- Renaming course-managed folders (e.g. `Day 1`, `Day 2`) can break the course plugin's internal lesson tracking — heed any "this may break the course" warning and don't proceed.
- Commit → Push workflow: stage files → write a descriptive commit message → **Commit and Push**.
