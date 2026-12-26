"""Scale SRT timestamps while preserving dialogue."""
from fractions import Fraction
import re


def stamp(value, speed):
    if not re.fullmatch(r"[0-9]{2,}:[0-5]\d:[0-5]\d,\d{3}", value):
        raise ValueError(f"Malformed timestamp {value}")
    h, m, s, ms = map(int, re.split("[:,]", value))
    return round((((h * 60 + m) * 60 + s) * 1000 + ms) / speed)


def format_time(t):
    seconds, ms = divmod(t, 1000)
    minutes, s = divmod(seconds, 60)
    h, m = divmod(minutes, 60)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def analyze(text):
    first, _, body = text.replace("\r\n", "\n").partition("\n")
    speed = Fraction(first)
    if speed <= 0:
        raise ValueError("Speed must be positive")
    cues = []
    for block in re.split(r"\n[ \t]*\n+", body.strip()):
        index, timing, dialogue = block.split("\n", 2)
        start, end = [stamp(x.strip(), speed) for x in timing.split("-->")]
        if not index.isdigit() or end <= start:
            raise ValueError(f"Invalid cue {index}")
        cues.append(f"{index}\n{format_time(start)} --> {format_time(end)}\n{dialogue}")
    return dict(count=len(cues), srt="\n\n".join(cues) + "\n")

    
if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="UTF-8 input")
    args = parser.parse_args()
    try:
        report = analyze(args.file.read_text(encoding="utf-8-sig"))
        print(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, OSError, ArithmeticError, KeyError, TypeError) as error:
        parser.error(str(error))
