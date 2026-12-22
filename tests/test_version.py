# SPDX-License-Identifier: GPL-3.0-or-later
"""The handbook follows the current Stable release and never says its number.

./VERSION is written by iso/tools/release_name.py, for the tools and for
test_promises.py, which finds the release notes with it. No page and not
README.md repeats it: a number written for readers goes out of date.

    python3 -I -B tests/test_version.py

Running it runs every other test file of tests/ too, each one by path --
see SIDECARS at the bottom and the comment with it.
"""
import importlib.util
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
VERSION = (ROOT / "VERSION").read_text().strip()
README = (ROOT / "README.md").read_text()

PRODUCT = "Raye Linux"
PAGES = sorted(ROOT.rglob("*.md"))
LANGUAGES = ("en", "fr", "ru", "uk")


def test_version_is_a_release():
    """A beta ("1.0 Beta 2") or a stable release ("1.0")."""
    assert re.fullmatch(r"\d+(?:\.\d+)+(?: Beta(?: \d+)?)?", VERSION), VERSION


def test_no_page_says_a_release_number():
    """"Raye Linux 3.0" in a page is wrong as soon as the next one is out."""
    spelt = re.compile(PRODUCT + r"[ *_]{1,4}\d")
    bad = [f"{page.relative_to(ROOT)}:{n}: {line.strip()}"
           for page in PAGES
           for n, line in enumerate(page.read_text().splitlines(), 1)
           if spelt.search(line)]
    assert not bad, "a release number a reader will find out of date: " + "; ".join(bad)


def test_readme_follows_stable_in_every_language():
    head = README.split("| | Français")[0]
    assert head.count("**Stable**") == len(LANGUAGES), head


def test_the_update_page_names_every_channel():
    names = {"fr": ("Stable", "Bêta publique", "Bêta", "Dev")}
    for lang in LANGUAGES:
        page = next((ROOT / lang).glob("03-*.md"))
        text = page.read_text()
        assert '<a id="channels"></a>' in text, page
        for name in names.get(lang, ("Stable", "Public Beta", "Beta", "Dev")):
            assert f"- **{name}**" in text, f"{page.relative_to(ROOT)}: no channel {name}"


def test_both_languages_have_the_same_pages():
    """A chapter in one language only is a handbook that lies to half its
    readers about what it covers."""
    en = {p.name.split("-", 1)[0] for p in (ROOT / "en").glob("*.md")}
    fr = {p.name.split("-", 1)[0] for p in (ROOT / "fr").glob("*.md")}
    assert en == fr, f"only in en: {sorted(en - fr)}, only in fr: {sorted(fr - en)}"


def series(version):
    """3.0.2 and "3.0 Beta 2" both belong to 3.0."""
    return re.match(r"\d+\.\d+", version).group()


def test_version_is_the_public_release():
    """iso/VERSION decides the number. On a Dev tree ("4.0 Dev") it is the
    next one, and iso/tools/release.conf keeps the public release. A point
    release keeps the pages of its series. A lone clone says so out loud."""
    source = ROOT.parent / "iso" / "VERSION"
    if not source.is_file():
        print(f"no sibling {source}: cross-check skipped, ./VERSION not compared")
        return
    wanted = source.read_text().strip()
    if wanted.endswith(" Dev"):
        conf = (ROOT.parent / "iso" / "tools" / "release.conf").read_text()
        wanted = re.search(r"^RELEASE=(.+)$", conf, re.M).group(1)
    assert series(VERSION) == series(wanted), (
        f"./VERSION is {VERSION!r}, the public release is {wanted!r}")


# The launcher of the tree runs ONE command for this repo
# (raye_tests_suites.py: handbook/version), and that table is in another
# repo. A second test file left to be registered there is a second file
# nobody runs, so this one runs them all.
#
# Named one by one, never globbed. A glob that matched nothing would
# drop a whole suite out of the gate without a line of output -- the same
# silence as a test that skips itself. A file in tests/ that is missing
# here fails below, so the list cannot fall behind either.
#
# And loaded by PATH, not by name: python3 -I implies -P, which keeps
# the script's own directory out of sys.path, so `import test_promises`
# raises ModuleNotFoundError (measured, CPython 3.13.5).
SIDECARS = ("test_promises.py", "test_hyprland_guide.py")


def run(cases):
    """Every test_* of a namespace; returns how many failed."""
    bad = 0
    for name, case in sorted(cases.items()):
        if not name.startswith("test_"):
            continue
        try:
            case()
        except AssertionError as error:
            bad += 1
            print(f"FAIL - {name}: {error}")
        except Exception as error:
            # Not an assertion -- a file that is not there, a source read
            # the wrong way. It still has to print a red line: a traceback
            # on its own counts as nothing at all.
            bad += 1
            print(f"FAIL - {name}: {type(error).__name__}: {error}")
        else:
            print(f"ok - {name}")
    return bad


def sidecars():
    """The other test files of tests/, loaded by path."""
    here = pathlib.Path(__file__).resolve().parent
    mine = pathlib.Path(__file__).name
    on_disk = {p.name for p in here.glob("test_*.py")} - {mine}
    missing = sorted(on_disk - set(SIDECARS))
    assert not missing, (
        f"tests/{', tests/'.join(missing)} would not be run: add it to "
        f"SIDECARS in tests/{mine}")
    out = []
    for name in SIDECARS:
        path = here / name
        assert path.is_file(), f"{path} is in SIDECARS and not on disk"
        spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        out.append(module)
    return out


if __name__ == "__main__":
    bad = run(dict(globals()))
    # Wrapped so a broken list prints a red LINE and not only a traceback:
    # the launcher counts "ok -" and "FAIL -" lines, and a traceback alone
    # would leave a tally of nothing but passes next to a non-zero exit.
    try:
        found = sidecars()
    except Exception as error:
        bad += 1
        found = []
        print(f"FAIL - sidecars: {type(error).__name__}: {error}")
    for module in found:
        bad += run(vars(module))
    sys.exit(1 if bad else 0)
