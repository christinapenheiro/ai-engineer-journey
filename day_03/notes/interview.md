1\. `try`**,&#x20;**`except`**,&#x20;**`else`**, and&#x20;**`finally`**:**

- `try`: Runs code that might cause an error.
- `except`: Handles the error.
- `else`: Runs if no error occurs.
- `finally`: Always runs, whether an error occurs or not.

2\. **Why catch specific exceptions?**\
To handle only expected errors and avoid hiding unexpected bugs. Bare `except:` catches almost everything.

3\. **What does&#x20;**`with`**&#x20;do?**\
It manages resources automatically. For files, it ensures the file closes properly, even if an error occurs.

4\. **JSON vs CSV:**

- **JSON:** Best for structured data, nested dictionaries, and lists.
- **CSV:** Best for tabular data, like spreadsheets.
- JSON cannot directly store Python-specific objects like sets, functions, or custom class instances.

5\. **Why are CSV values strings?**\
CSV stores text, not data types. This can cause bugs when performing calculations because numbers may be treated as strings (e.g., `"10" + "20"` gives `"1020"`).

6\. **Why keep secrets in&#x20;**`.env`**?**\
To keep passwords, API keys, and other secrets separate from code and prevent accidentally exposing them on GitHub.