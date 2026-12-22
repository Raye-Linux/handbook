# Developer guide

Developers write code for Raye Linux. This page is the short version of how
we work.

## Before you start

- Read **Community rules** and **Roles and levels**.
- **Give your GitHub username** to the bot when it asks (within 48 hours),
  otherwise the role is removed and you will have to apply again.
- **Clean-room rule, no exceptions.** Never copy or port code, settings or
  patches from CachyOS, Bazzite, Nobara or any other distribution. Study what
  goes wrong, then write your own solution.

## Where the code is

All the repositories are in the Raye-Linux organisation on GitHub
(https://github.com/Raye-Linux): iso, kernel, settings, theme, store, files,
update, website, handbook and the others. The same repositories are mirrored
on Codeberg, GitLab and the Raye Forgejo.
The `raye-shade` repository contains the packages, configuration and documentation for Raye Shade (the security edition of Raye Linux).

## How you work

1. **One task at a time.** A proposed task is optional: the bot sends you an
   offer with a link, and declining costs nothing. Once you accept it, finish
   it by its deadline (2 points lost, once, if you miss it) before you take
   the next one.
2. **Branch `dev`.** Every change goes to `dev`, never to `main`. The owner
   moves `dev` to `main` when it is ready.
3. **Tests first.** Write the test that fails without your change, then the
   change. No change without a test unless it is only text.
4. **Pull request.** Open a PR against `dev`. The title is one short English
   sentence. No generated signatures or AI attributions in the commits.
5. **Every PR is checked automatically**, every few minutes, and a human can
   review it. A merged PR earns points, a red build or a reverted PR costs
   some.
6. **Check before you start.** Search the open PRs and the recent commits of
   the repository: if someone is on it, take something else.
7. **Stability first.** Every change must be measurable and reversible, and
   must never risk boot, updates or user data.

## Proof for a task

When you finish a task, send the proof on the task page: a link (pull request
or commit) or a screenshot, plus a short text. Fake proofs cost points.

## Lab server

Access to the lab server is level 3. It is the owner's decision, one person
at a time, never automatic. Without it, you work from the repositories only.

## Getting further

Your Trust Score goes up with merged pull requests and green builds. At 70
points and after 3 days you become a **senior developer**.
