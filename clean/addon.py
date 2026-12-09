"""The clean-room rewrite: a program rebuilt from what it does, in Dylem's own shape (not its own names and layout).
Since Dylem 0.1.7 this is an add-on: the translation gives the same answers and is about 3.5x faster, so it is the
built-in way. Put this folder in Dylem's add-ons folder (`dylem addons`) to have the clean kinds back."""

ABOUT = "Rebuilt from what it does, in Dylem's own shape"
KINDS = [  # kind, file ending, language written, tile title, whole folders too
    ("clean", "_clean.py", "python", "Clean Python", True),
    ("clean-c", "_clean.c", "c", "Clean C", True),
    ("clean-js", "_clean.js", "js", "Clean JavaScript", True),
    ("clean-rust", "_clean.rs", "rust", "Clean Rust", True),
    ("clean-exe", "_clean.exe", None, "Clean Windows program", True),
    ("clean-dll", "_clean.dll", None, "Clean library (.dll)", False),
]


def setup(x):
    for kind, ending, target, title, folder in KINDS:
        x.output(kind, ending, None, title, ABOUT, target=target, folder=folder)
