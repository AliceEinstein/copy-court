# Contributing

Copy Court has two source files for its runtime instructions: `SKILL.md` and `references/cliche-library.md`. Do not hand-edit `copy-court.prompt.md`; regenerate it with:

```sh
python3 scripts/build-single-file.py
```

Before opening a pull request, run:

```sh
python3 scripts/build-single-file.py --check
python3 -m unittest discover -s tests -v
skills-ref validate "$PWD"
```

The `validate` GitHub Actions job must pass before merging. The maintainer should protect `main` against force-push and deletion and require the `validate` status check on pull requests.
