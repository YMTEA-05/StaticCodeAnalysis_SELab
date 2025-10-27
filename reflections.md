# Lab 5: Static Analysis Reflection

## 1. Which issues were the easiest to fix, and which were the hardest? Why?

* **Easiest:** The easiest fixes were the direct, single-line changes flagged by all tools.
    * **`Use of eval`**: This was the simplest. The line was clearly dangerous and served no purpose, so the fix was just to delete it.
    * **`Unused import logging`**: Similar to `eval`, this was a simple deletion of an unnecessary line.
    * **`Bare 'except'`**: This was also easy. The tools identified the line, and the logical fix was to replace the bare `except:` with the specific `except KeyError:` that the `try` block was likely to produce.

* **Hardest:** The "hardest" issue wasn't a single error but the Pylint warning about **`Using the global statement`** (`W0603`). This wasn't a one-line fix. It pointed to a fundamental design flaw. Fixing it required re-architecting the *entire* program to remove the `global stock_data` variable.

## 2. Did the static analysis tools report any false positives? If so, describe one example.

No, I did not encounter any significant false positives in the initial reports. All the high-priority issues flagged by the tools were legitimate and critical problems with the original code.

## 3. How would you integrate static analysis tools into your actual software development workflow?

Based on the lab, I would integrate these tools at two key points:

1.  **Local Development (Pre-Commit):** I would use a `pre-commit` Git hook. This hook would be configured to automatically run the fastest tools, like `flake8` and `bandit`, on any files I've changed *before* I'm allowed to finalize a commit. 

2.  **Continuous Integration (CI/CD):** I would set up a GitHub Actions workflow (or similar CI pipeline). This workflow would trigger on every new pull request and run the *full* suite of tools. This acts as a centralized "quality gate" and catches issues the developer might have missed locally.

## 4. What tangible improvements did you observe in the code quality, readability, or potential robustness after applying the fixes?

The improvements were dramatic and went far beyond just making the tools pass.

* **Robustness & Security:** The code is fundamentally safer. Removing `eval()` eliminated a code execution vulnerability. Fixing the `dangerous-default-value` bug ensures the `add_item` logging works correctly. Replacing the `bare-except` with `except KeyError:` means the program will no longer silently fail on *other* errors, making it much easier to debug.

* **Maintainability:** By fixing the `global-statement` warning, the code no longer relies on a shared global variable. Each function is now "purer," receiving its data as parameters and returning results. This makes the code drastically easier to test, reason about, and reuse.

* **Readability:** The code is much cleaner. Adding docstrings (addressing `C0114` and `C0116`) explains *what* each function does. Using consistent `snake_case` naming (addressing `C0103`) makes the code look professional and standard. Switching to f-strings (addressing `C0209`) makes the logging and printing statements easier to read.