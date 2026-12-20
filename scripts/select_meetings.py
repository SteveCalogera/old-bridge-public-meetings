"""List one board's meetings on YouTube within a date range.

  python scripts/select_meetings.py BOARD FROM TO [--plan]

  BOARD     a key in config/boards.json (council, planning-board, zoning-board, ...)
  FROM, TO  2025, 2025-03, 2025-03-15 or "now"
  --plan    print a plain-language summary instead of the id|title list

Prints "id|title" lines (newest first) for batch.sh. The meeting's date is the date in its
YouTube title.

Optional fields in a board's config/boards.json entry:
  "channel"         YouTube channel URL, for a body that isn't on the township channel (e.g. the
                    Board of Education). Default: the township channel.
  "playlist"        may be left out when the board has no playlist: every upload and live stream
                    on the channel whose title matches "title_match" is used instead.
  "flexible_dates"  true to also read dates like "Jan 7, 2020" or "10/28/2025" in titles. The
                    library title then gets the date written out ("October 28, 2025"), the form
                    publish.py reads. Also records every video of the playlist in config/youtube-playlist.tsv, which
publish.py uses to link timestamps to the video.
"""
import calendar
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOARDS = ROOT / "config" / "boards.json"
PLAYLIST_TSV = ROOT / "config" / "youtube-playlist.tsv"
VIDEO_DATES = ROOT / "config" / "video-dates.tsv"
CHANNEL = "https://www.youtube.com/channel/UCW9229bJpOSZ6Fl6yWZSQbA"
MONTHS = {m: i for i, m in enumerate(
    "January February March April May June July August September October November December".split(), 1)}
DATE_RE = re.compile(r"(" + "|".join(MONTHS) + r") (\d{1,2})(?:st|nd|rd|th)?,? (\d{4})")
# Other ways a title can carry its date (only for boards with "flexible_dates")
SHORT_RE = re.compile(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sept?|Oct|Nov|Dec)\.? (\d{1,2})(?:st|nd|rd|th)?,? (\d{4})\b")
NUMERIC_RE = re.compile(r"\b(\d{1,2})[/.-](\d{1,2})[/.-](\d{4}|\d{2})\b")


def title_date(title):
    m = DATE_RE.search(title)
    if not m:
        return None
    try:
        return dt.date(int(m.group(3)), MONTHS[m.group(1)], int(m.group(2)))
    except ValueError:
        return None


def written_out(title):
    """Title with a short or numeric date ("Jan 7, 2020", "10/28/2025") written out in full
    ("January 7, 2020"), so publish.py and title_date() can read it. None if it has no such date."""
    if DATE_RE.search(title):
        return title
    m = SHORT_RE.search(title)
    if m:
        mo = next(i for name, i in MONTHS.items() if name.startswith(m.group(1)[:3]))
        y, d = int(m.group(3)), int(m.group(2))
    else:
        m = NUMERIC_RE.search(title)
        if not m:
            return None
        mo, d, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        y += 2000 if y < 100 else 0
    try:
        day = dt.date(y, mo, d)
    except ValueError:
        return None
    full = f"{calendar.month_name[day.month]} {day.day}, {day.year}"
    before, after = title[:m.start()].rstrip(" -–,"), title[m.end():]
    return re.sub(r"\s+", " ", f"{before} {full}{after}").strip()


def parse_bound(s, end):
    if s == "now":
        return dt.date.today()
    parts = [int(p) for p in s.split("-")]
    y = parts[0]
    mo = parts[1] if len(parts) > 1 else (12 if end else 1)
    d = parts[2] if len(parts) > 2 else (calendar.monthrange(y, mo)[1] if end else 1)
    return dt.date(y, mo, d)


def base_title(title):
    """Title without notes like "(Enhanced Audio)", used to spot two uploads of one meeting."""
    return re.sub(r"\s*\([^)]*\)\s*$", "", title).strip()


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    plan = "--plan" in sys.argv
    if len(args) != 3:
        sys.exit(__doc__)
    boards = json.loads(BOARDS.read_text(encoding="utf-8"))
    key, lo, hi = args[0], parse_bound(args[1], False), parse_bound(args[2], True)
    if key not in boards or key.startswith("_"):
        sys.exit(f"unknown board '{key}'. Known: {', '.join(k for k in boards if not k.startswith('_'))}")
    board = boards[key]
    channel = board.get("channel") or CHANNEL

    rows = []
    if board.get("playlist"):
        out = subprocess.run(
            ["yt-dlp", "--flat-playlist", "--print", "%(id)s\t%(title)s\t%(duration)s",
             f"https://www.youtube.com/playlist?list={board['playlist']}"],
            capture_output=True, text=True)
        rows = [l.split("\t") for l in out.stdout.splitlines() if l.count("\t") == 2]
        if not rows:
            sys.exit(f"could not list the playlist (no internet?): {out.stderr.strip()[-300:]}")

    # Videos whose title has no date (mostly 2020-2022 Zoom meetings) get their meeting date and a
    # library title from config/video-dates.tsv; "skip" there drops a second upload of one meeting.
    dated = {}
    if VIDEO_DATES.exists():
        for line in VIDEO_DATES.read_text(encoding="utf-8").splitlines():
            p = line.split("\t")
            if len(p) >= 4 and not line.startswith("#"):
                dated[p[0]] = (p[1], p[3])

    # The township sometimes forgets to add a meeting to the board's playlist, so also look at
    # every upload and live stream on the channel. A title already in the playlist is skipped:
    # the channel can hold extra pieces of a stream that the playlist has as one video.
    in_playlist = {base_title(t) for _, t, _ in rows}
    extra = {}
    for tab in ("videos", "streams"):
        ch = subprocess.run(
            ["yt-dlp", "--flat-playlist", "--print", "%(id)s\t%(title)s\t%(duration)s", f"{channel}/{tab}"],
            capture_output=True, text=True)
        for l in ch.stdout.splitlines():
            if l.count("\t") != 2:
                continue
            vid, title, dur = l.split("\t")
            # a video dated by hand for this board always counts, whatever its title says
            if dated.get(vid, ("", ""))[0] != key and (
                    base_title(title) in in_playlist or not re.search(board["title_match"], title, re.I)):
                continue
            extra[vid] = [vid, title, dur]
    not_in_playlist = [t for _, t, _ in extra.values()]
    rows += list(extra.values())
    if not rows:
        sys.exit(f"could not list any {board['name']} videos on {channel} (no internet?)")

    rows = [[vid, dated[vid][1] if vid in dated else title, dur]
            for vid, title, dur in rows if dated.get(vid, ("", ""))[0] != "skip"]
    if board.get("flexible_dates"):
        rows = [[vid, written_out(title) or title, dur] for vid, title, dur in rows]

    # remember every video's id so publish.py can link to it
    known = {}
    if PLAYLIST_TSV.exists():
        for line in PLAYLIST_TSV.read_text(encoding="utf-8").splitlines():
            p = line.split("\t")
            if len(p) >= 2:
                known[p[0]] = line
    for vid, title, dur in rows:
        if title not in ("[Private video]", "[Deleted video]"):
            known[vid] = f"{vid}\t{title}\t{dur if dur != 'NA' else ''}"
    PLAYLIST_TSV.write_text("\n".join(known.values()) + "\n", encoding="utf-8")

    picked, undated, live = {}, [], []
    for vid, title, dur in rows:
        if not re.search(board["title_match"], title, re.I):
            continue
        d = title_date(title)
        if d is None:
            undated.append(title)
            continue
        if not lo <= d <= hi:
            continue
        if dur == "NA":          # still live or processing on YouTube: try again later
            live.append(title)
            continue
        k = base_title(title)
        # two uploads of one meeting: prefer the "(Enhanced Audio)" one
        if k in picked and "enhanced" not in title.lower():
            continue
        picked[k] = (d, vid, title, float(dur))

    chosen = sorted(picked.values(), reverse=True)
    if plan:
        hours = sum(c[3] for c in chosen) / 3600
        print(f"{board['name']}, {lo} to {hi}: {len(chosen)} meetings, {hours:.0f} hours of video.")
        for d, vid, title, _ in chosen:
            print(f"  {d}  {title}")
        missed = [t for t in not_in_playlist if any(t == c[2] for c in chosen)]
        if missed and board.get("playlist"):
            print("Found on the township channel but missing from the board's playlist: " + "; ".join(missed))
        if live:
            print("Not ready yet on YouTube (still live or processing): " + "; ".join(live))
        if undated:
            print(f"{len(undated)} videos (playlist or channel) have no date in the title and were skipped.")
    else:
        for d, vid, title, _ in chosen:
            print(f"{vid}|{title}")


if __name__ == "__main__":
    main()
