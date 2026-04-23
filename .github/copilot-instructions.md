# Workflow

The environment variable `DEPS_IMAGE` contains the Docker image with all dependencies pre-installed.
**All project code and tests MUST run inside this container:**

```bash
docker run --rm -v "$(pwd):/repo" -w /repo "$DEPS_IMAGE" python3 -m pytest tests/test_more.py::ReplaceTests::test_basic tests/test_more.py::ReplaceTests::test_count tests/test_more.py::ReplaceTests::test_iterable_substitutes tests/test_more.py::ReplaceTests::test_window_size tests/test_more.py::ReplaceTests::test_window_size_count -xvs
```

Do NOT `pip install` on the host — the container already has everything.
Make sure all tests passed after making changes.
