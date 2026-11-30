1\. **Virtual environment:** An isolated Python environment for a project. It keeps project dependencies separate and prevents package conflicts.

2\. `pyproject.toml`**&#x20;vs&#x20;**`uv.lock`**:**

- `pyproject.toml`: Defines project information and dependencies.
- `uv.lock`: Records exact dependency versions for reproducible installations.
- **Commit both** to Git.

3\. **Module vs package:**

- Module: A single Python `.py` file.
- Package: A directory containing related Python modules.
- `__init__.py`: Marks a directory as a regular Python package and can contain package initialization code.

4\. `if __name__ == "__main__":`: Runs the code inside it only when the file is executed directly, not when imported as a module.

5\. **Pydantic model vs dataclass:** Both organize data into objects. Pydantic adds automatic data validation, type checking, and data conversion.

6\. **Pydantic type conversion:**

- `"95000"` → Converts to `95000` (integer).
- `"lots"` → Raises a `ValidationError` because it cannot convert the string into an integer.