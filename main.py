"""Review Your Human, In One Line -- revised entry program (Akun 1).

Rewritten from scratch by the reviser. The review line is assembled from
named parts instead of stored as one literal, and the output step is split
into small helpers behind a ``main(argv)`` entry point that returns an
exit code.

Pure Python standard library. No network access, no input files.
"""

import os
import sys

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
OUTPUT_FILENAME = "entry.txt"
OUTPUT_MODE = 0o644

_OPENING = "Always on time, every day."
_PUNCHLINE = "Still can't find the Any key."
_STARS_GIVEN = 4
_STARS_TOTAL = 5
_CLOSER = "one star docked until he does."


class Review:
    """Holds the pieces of the one-line review and renders them."""

    def __init__(self, opening, punchline, stars_given, stars_total, closer):
        self.opening = opening
        self.punchline = punchline
        self.stars_given = stars_given
        self.stars_total = stars_total
        self.closer = closer

    def _star_rating(self):
        full = "\u2605" * self.stars_given
        empty = "\u2606" * (self.stars_total - self.stars_given)
        return full + empty

    def render(self):
        tail = self._star_rating() + " \u2014 " + self.closer
        return " ".join([self.opening, self.punchline, tail])


def _review_line():
    review = Review(_OPENING, _PUNCHLINE, _STARS_GIVEN, _STARS_TOTAL, _CLOSER)
    return review.render()


def _output_path():
    # Resolve the output directory (env override first, /output fallback),
    # then join it with the fixed output filename.
    directory = os.environ.get(OUTPUT_ENV_VAR) or DEFAULT_OUTPUT_DIR
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, OUTPUT_FILENAME)


def _write_text(path, text):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, OUTPUT_MODE)


def main(argv=None):
    del argv  # no CLI arguments are accepted
    _write_text(_output_path(), _review_line())
    return 0


if __name__ == "__main__":
    sys.exit(main())
