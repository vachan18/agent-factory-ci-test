# agent-factory-ci-test

A small sample project that tests the [example CI check](https://github.com/vachan18/agent-factory/tree/main/examples/ci) of Agent Factory in a real repository. It is not a product.

- `main` is a complete setup made with Agent Factory 0.9.1.
- Each pull request changes one thing or uses another profile. Its title says whether the check should pass or fail. The failing ones are meant to stay open and must not be merged.

The sample program is [`greet.py`](greet.py). Notes on its text are in `docs/wording.md`.
