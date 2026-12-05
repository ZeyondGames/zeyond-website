"""Copy only the devlog posts of the last N days into the site before it is built.

Usage: public_posts.py <archive _posts dir> <site _posts dir>

The window is today and the previous DAYS-1 days in Istanbul time, judged by the
YYYY-MM-DD prefix of each file name (the same date Jekyll uses). Only counts are
printed: this repository is public, so its workflow logs must not name archived
posts.
"""
import datetime
import os
import re
import shutil
import sys
import zoneinfo

DAYS = 7
ZONE = zoneinfo.ZoneInfo("Europe/Istanbul")
NAME = re.compile(r"^(\d{4})-(\d{2})-(\d{2})-[^/]+\.(md|markdown|html)$")


def main(src, dst):
    today = datetime.datetime.now(ZONE).date()
    first = today - datetime.timedelta(days=DAYS - 1)
    os.makedirs(dst, exist_ok=True)
    kept = skipped = 0
    for name in sorted(os.listdir(src)):
        m = NAME.match(name)
        if not m:
            skipped += 1
            continue
        day = datetime.date(int(m[1]), int(m[2]), int(m[3]))
        if first <= day <= today:
            shutil.copyfile(os.path.join(src, name), os.path.join(dst, name))
            kept += 1
        else:
            skipped += 1
    print(f"Public posts: {kept} (window {first} .. {today}); left in the archive: {skipped}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
