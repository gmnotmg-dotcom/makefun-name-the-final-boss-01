"""Entry for make.fun's "Name the Final Boss" bounty.

Writes one short, original final-boss name -- and nothing else -- to
entry.txt inside the directory named by the MAKEFUN_OUTPUT_DIR
environment variable (default /output). Python 3.13, standard library
only.
"""

import os

# Three words built for the last encounter of a game. "Amen" is the
# final word of every prayer; prefixed with "The Last" it promises
# there is nothing after it -- no sequel, no mercy, no next screen.
# Short enough to be shouted, strange enough to be remembered days
# later, and it carries its menace without explaining itself.
BOSS_NAME = "The Last Amen"


def main() -> None:
    # Guard the sealed gate locally: the name must be 1-60 characters
    # and not only white space, or the entry never reaches the judge.
    assert 1 <= len(BOSS_NAME) <= 60 and BOSS_NAME.strip(), "invalid boss name"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(BOSS_NAME)


if __name__ == "__main__":
    main()
