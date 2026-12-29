# Translator guide

Translators make Raye Linux speak your language: the desktop, the apps, the
website and this handbook.

## Before you start

- Read **Community rules** and **Roles and levels**.
- Give your **GitHub username** when the bot asks (within 48 hours).

## How you work

1. Your translation task is **given to you** for your own language(s): it is
   mandatory and has a deadline (see Tasks in "Roles and levels"). Other
   tasks from the Tasks list are optional: take **one at a time** (a
   language, an app, a page). Need more time? Say so on the task page.
2. Work in the translation files of the repository, on the `dev` branch, and
   send a pull request against `dev`.
3. Keep the **same terms** as the rest of Raye: look at what the other pages
   and apps already say before you invent a word.
4. Keep the **same tone**: short, plain words, for people coming from
   Windows. No jargon where a plain word works.
5. **Check your text in the real interface**: a long word can break a
   button. Never translate a command, a file name or a variable.
6. Do not machine-translate and send. You may use a tool to help, but you
   read and fix every line.

## Where the translation files live

There is **no single "translation repository"** and **no `translations/` folder**.
Each Raye Linux repository has its own `po/<lang>/` folder on the **`dev`** branch:

- `Raye-Linux/installer` → `po/<lang>/` (Calamares installer & first-run)
- `Raye-Linux/settings` → `po/<lang>/raye-settings.po` (Raye Settings)
- `Raye-Linux/store` → `po/<lang>/` (Raye Store)
- `Raye-Linux/files` → `po/<lang>/` (template: `po/raye-files.pot`)
- `Raye-Linux/apps` → `<app>/po/<lang>/` (`calendar`, `clock`, `controlpanel`, `graphics`, `portal`, `regedit`, `scan`, `taskmanager`)
- `Raye-Linux/theme` → `shell/po/<lang>/` and `style/po/<lang>/`

## Adding a new language folder (e.g. `po/nl/`)

If your language folder does **not** exist yet in a repository, **yes — create it yourself!**

1. Switch to the `dev` branch and create `po/<lang>/` (for example `po/nl/` for Dutch).
2. Copy the `.pot` template if the repo has one (such as `files/po/raye-files.pot`), or copy an existing `.po` file (for example from `po/fr/` or `po/de/`) with the exact same filename.
3. Update the header line to `Language: <lang>\n` (for example `Language: nl\n`).
4. Keep every `msgid` unchanged and write your translation in each `msgstr`.
5. You do **not** need to edit `CMakeLists.txt` — the build automatically compiles and installs every `po/<lang>/` catalogue it finds.
6. Open a pull request against the **`dev`** branch and submit the PR link as proof on `/api/team/me` or via `/tasks`.

## Languages

English is the source. French is maintained by the team. For another
language, say so in the `#translators` channel before you start, so two people
do not do the same work.

## Getting further

Merged translations earn points. At 70 points and after 3 days you become a
**senior translator**, who can review other people's translations.
