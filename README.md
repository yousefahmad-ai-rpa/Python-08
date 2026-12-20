# 42 Amman Discovery Piscine — Python Module 8

Six exercises on defining and calling functions, returning values, handling command-line arguments, and understanding local variable scope.

## Project structure

| Exercise | Submission file | What it demonstrates |
| --- | --- | --- |
| 00 — Discovering Functions | [`hello_all.py`](ex00/hello_all.py) | Define and call `hello()` to print a greeting. |
| 01 — Upcase It | [`upcase_it.py`](ex01/upcase_it.py) | Pass a string to a function, return its uppercase form, and print the result. |
| 02 — Downcase All | [`downcase_all.py`](ex02/downcase_all.py) | Convert each command-line argument to lowercase with `downcase_it()`. |
| 03 — Greetings for All | [`greetings_for_all.py`](ex03/greetings_for_all.py) | Use a default parameter and check the type of an argument with `isinstance()`. |
| 04 — Functions Everywhere | [`functions_everywhere.py`](ex04/functions_everywhere.py) | Use `shrink()` and `enlarge()` to produce strings of exactly eight characters. |
| 05 — Scope That | [`scope_that.py`](ex05/scope_that.py) | Observe how assigning to an integer parameter inside `add_one()` affects local scope. |

## Run the examples

Use Python 3. Open PowerShell in the directory that contains `ex00` through `ex05`.

```powershell
python --version
```

### Exercise 00 — Discovering Functions

```powershell
python .\ex00\hello_all.py
```

```text
Hello, everyone!
```

Calling `hello()` runs the `print()` statement inside the function.

### Exercise 01 — Upcase It

```powershell
python .\ex01\upcase_it.py
```

```text
HELLO
```

`upcase_it("hello")` returns `"HELLO"`. The surrounding `print()` displays that return value.

### Exercise 02 — Downcase All

```powershell
python .\ex02\downcase_all.py "HELLO WORLD" "I understood Arrays well!"
```

```text
hello world
i understood arrays well!
```

`sys.argv[1:]` selects the values after the script name. Quoting a phrase with spaces passes it as a single argument. Running `python .\ex02\downcase_all.py` with zero arguments prints `none`.

### Exercise 03 — Greetings for All

```powershell
python .\ex03\greetings_for_all.py
```

```text
Hello, Alexandra.
Hello, Wil.
Hello, noble stranger.
Error! It was not a name.
```

The example calls `greetings("Alexandra")`, `greetings("Wil")`, `greetings()`, and `greetings(42)` inside the script. The third call uses the default name. The fourth call receives an integer and prints the error message.

### Exercise 04 — Functions Everywhere

```powershell
python .\ex04\functions_everywhere.py "lol" "physically" "backpack"
```

```text
lolZZZZZ
physical
backpack
```

| Length | Operation |
| ---: | --- |
| Fewer than 8 | `enlarge()` adds uppercase `Z` characters to reach 8. |
| More than 8 | `shrink()` displays the first 8 characters using a slice. |
| Exactly 8 | The script prints the argument directly. |

Running `python .\ex04\functions_everywhere.py` with zero arguments prints `none`.

### Exercise 05 — Scope That

```powershell
python .\ex05\scope_that.py
```

For an initial value of `42`, the output is the following.

```text
42
42
```

The script prints its variable before and after calling `add_one(number)`. Inside the function, `number += 1` assigns the incremented integer to the local parameter. Both print calls in the script read the original variable.

## Linux submission and direct execution

Place the exercise folders inside `~/discovery_piscine/module8`. Use Bash to give all six scripts executable permissions.

```bash
cd ~/discovery_piscine/module8
chmod +x ex00/hello_all.py ex01/upcase_it.py ex02/downcase_all.py ex03/greetings_for_all.py ex04/functions_everywhere.py ex05/scope_that.py
```

Run a script directly by using its relative path.

```bash
./ex04/functions_everywhere.py 'lol' 'physically' 'backpack' | cat -e
```

```text
lolZZZZZ$
physical$
backpack$
```

`cat -e` displays `$` at the end of each line. The marker makes the line breaks visible during peer evaluation.
