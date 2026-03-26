# Contributing

Contributions are welcome. This project accepts pull requests on [GitHub](https://github.com/wickedbyte/int-to-uuid-py).

## Communication Channels & Reporting Bugs

You can find help and discussion at the
project's [GitHub Issues page](https://github.com/wickedbyte/int-to-uuid-py/issues). Please use the issue tracker to
report any bugs found with this project.

When submitting a bug report, please include enough information to reproduce the bug. A good bug report includes the
following sections:

- **Description**: Provide a short and clear description of the bug.
- **Steps to Reproduce**: Provide steps to reproduce the behavior you are experiencing.
- **Expected Behavior**: Provide a short and clear description of what you expect to happen.
- **Environment Details**: Python version, operating system, and package version.
- **Additional Context**: Provide any additional context that may help us debug the problem.

## Fixing Bugs

This project welcomes pull requests to fix bugs! If you see a bug report that you'd like to fix, please feel free to do
so.

## Adding New Features

If you have an idea for a new feature, it's a good idea to check out
the [issues](https://github.com/wickedbyte/int-to-uuid-py/issues) or
active [pull requests](https://github.com/wickedbyte/int-to-uuid-py/pulls) first to see if anyone is already working on
the feature. Feel free to submit an issue first, asking whether the feature is beneficial to the project.

When you do begin working on your feature, here are some guidelines to consider:

- Your pull request description should clearly detail the changes you have made.
- Please **write tests** for any new features you add.
- Please **ensure that tests pass** before submitting your pull request.
- **Use topic/feature branches.** Please do not ask to pull from your main branch.
- **Submit one feature per pull request.**

## Developing

To develop this project, you will need [Python](https://www.python.org) 3.10 or greater
and [uv](https://docs.astral.sh/uv/).

After cloning this repository locally, execute the following commands:

```bash
cd /path/to/repository
uv sync
```

### Running Tests

```bash
uv run pytest
```

### Linting and Formatting

```bash
uv run ruff check .
uv run ruff format --check .
```

### Type Checking

```bash
uv run mypy src/ tests/
```
