"""World's Worst Alarm Clock: Wake the Cat.

The picture (entry.png, 1024x1024, no captions, no text) was drawn
for this bounty: a hopeless little alarm clock, bells bent, spring
popped, sweating and flailing, pinned under one heavy paw of an
impossibly sleepy orange cat who has not noticed a thing.
This program copies that picture to entry.png in the output directory.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    assert os.path.getsize(source) <= 1048576  # the bounty's 1 MiB gate
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
