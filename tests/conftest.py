"""Shared test setup.

The 52M tokenizer and the model weights are training artifacts and are not in the repository (see .gitignore), so a
fresh clone has neither. The weight fixtures already skip when their file is absent; the tokenizer had no such guard,
so on CI every test in the five files that need it errored at fixture time with the tokenizer library's Rust error
("No such file or directory (os error 2)") instead of skipping with a reason.

Now they skip, and the reason says why. Put a tokenizer at weights_52m/tokenizer.json and the same tests run.
"""

import os

import pytest

TOKENIZER_52M = os.path.join(os.path.dirname(__file__), "..", "weights_52m", "tokenizer.json")


@pytest.fixture(scope="session")
def tokenizer_path():
    if not os.path.exists(TOKENIZER_52M):
        pytest.skip(
            "weights_52m/tokenizer.json is not in the repository (training artifact); "
            "build one with scripts/ or copy it in to run these tests"
        )
    return TOKENIZER_52M
