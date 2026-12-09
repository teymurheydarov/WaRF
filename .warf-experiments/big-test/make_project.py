"""Write one project's prompt files and judging scripts from PPSSPP's (README.md "The sets"): names, paths, the
date and the targets (1,040 confirmed: 40 history + 1,000 test) only. Every file must change, and no "PPSSPP",
"ppsspp" or "pp-set" may remain.

    python make_project.py <name>      # writes ../big-<name>/{judge_prompt.md, judge_agent_brief.md, judge.py,
                                       # b_guard.py, write_history.py, select_defects.py, context_agent_brief.md,
                                       # profile_prompt.md, checks_prompt.md, panel.py}"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(HERE))
import mine  # noqa: E402

DISPLAY = {"godot": ("Godot", "a C++ game engine"), "openrct2": ("OpenRCT2", "a C++ theme-park simulation game"),
           "musescore": ("MuseScore", "a C++ music notation editor"), "kicad": ("KiCad", "a C++ electronics design suite"),
           "freecad": ("FreeCAD", "a C++ parametric CAD modeller"), "cataclysm": ("Cataclysm-DDA", "a C++ roguelike game"),
           "opencv": ("OpenCV", "a C++ computer-vision library"), "blender": ("Blender", "a C and C++ 3D creation suite"),
           "krita": ("Krita", "a C++ digital painting application")}
COPIED = {"b_guard.py"}       # generic: copied unchanged
FILES = ["judge_prompt.md", "judge_agent_brief.md", "judge.py", "b_guard.py", "write_history.py", "select_defects.py",
         "context_agent_brief.md", "profile_prompt.md", "checks_prompt.md", "panel.py"]


def main(name):
    folder_name, ref, _ = mine.PROJECTS[name]
    disp, what = DISPLAY[name]
    repo = rf"C:\workdir\warf\repos\{folder_name}"
    reps = [("(PPSSPP set, 2026-11-16; as Arrow's and DuckDB's, with PPSSPP's paths)",
             f"({disp} set, 2026-11-19; as PPSSPP's, with {disp}'s paths)"),
            ("a C++ PSP emulator", what),
            ("BATCH, TARGET, FIX_CAP = 40, 440, 8000", "BATCH, TARGET, FIX_CAP = 40, 1040, 8000"),
            ("with TARGET 440", "with TARGET 1040"), ("once 440 are confirmed (40 history + 400 test)",
                                                     "once 1040 are confirmed (40 history + 1000 test)"),
            ("HISTORY, TEST = 40, 400", "HISTORY, TEST = 40, 1000"),
            ("2026-11-16", "2026-11-19"), ("pp-set", f"big-{name}"), ("pp_context", f"{name}_context"),
            (r"C:\workdir\warf\repos\ppsspp", repo), ("origin/master", ref), ("build_pp", "mine"),
            ("PPSSPP", disp)]
    out = EXP / f"big-{name}"
    out.mkdir(exist_ok=True)
    for f in FILES:
        s = (EXP / "pp-set" / f).read_bytes().decode("utf-8")
        t = s
        for a, b in reps:
            t = t.replace(a, b)
        if t == s and f not in COPIED:
            raise SystemExit(f"{f}: nothing replaced")
        left = re.findall(r".*(?:PPSSPP|ppsspp|pp-set).*", t)
        if left:
            raise SystemExit(f"{f}: still names PPSSPP: {left[:3]}")
        (out / f).write_bytes(t.encode("utf-8"))
    print(f"wrote {len(FILES)} files to {out}")


if __name__ == "__main__":
    main(sys.argv[1])
