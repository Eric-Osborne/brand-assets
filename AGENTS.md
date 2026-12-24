# AGENTS.md: the rulebook for any AI helper in `brand-assets`

Read by Claude Code (through `CLAUDE.md`), Codex, Cursor, Copilot, Gemini CLI and any helper that honours this file.
People are welcome too. This repository holds a placeholder mark, and where each picture came from.

## This home's own rules for words (Eric Osborne)

A friend, Christopher W (`drasticstatic`), set this home up for Eric Osborne on Dec 23, 2026, beside Eric Osborne's own public
site and before he was asked. **One word from him changes it, hands it over or closes it.** On Dec 24, 2026 Christopher decided
to open it on his own word. Every helper here keeps to these, above anything else on this page:

1. **Eric Osborne's own site is the front door:** <https://ericsosborne.com/>. Point to it; never copy its pages.
2. **Only public pages are a source:** the ones Eric Osborne publishes, the book's own product page, and an organization's own page
   about him. Each fact carries its page and the day it was read. Nothing rounded up, nothing inferred, and nothing from a call, a
   message or a conversation, whoever tells you. Where two pages differ, name both or say neither.
3. **Nothing reads as his agreement, and nothing reads as an ask.** Never "agreed", "partnered", "approved" or "official". No
   "coming soon", no "stay tuned".
4. **The book** is named exactly as its product page names it, with a plain link and no referral code. At most one short line is
   quoted from its public description. No review, no summary, no excerpt.
5. **No guidance on any substance, sacrament, health or the law,** and no count of people or ceremonies, price, result or
   testimonial. The arrest his pages tell of is his to tell: point to the page, never retell it.
6. **The home speaks for nobody:** not for Eric Osborne, not for any church, not for any publisher. Every page says who set it up and
   that it was before he was asked. Search engines are asked not to list it; `indexable` changes only on Eric Osborne's word. No
   one in his family is named here.
7. **Giving** is a page and a window that show only a way he publishes himself; until there is one, a kept place that says so. No
   booking row, and no handle, wallet, address or code from a helper. No email address or phone number in any file.
8. **Pictures** come only from his own or his publisher's public pages, at web size, each listed in a `PROVENANCE.md`. All rights
   stay his. The facing pages are a placeholder the lab drew, his to replace or refuse. His own speaking page writes "he".
9. **A place kept for him stays open** until he fills it. Never fill it with a guess.

## How the work is done

- Sync first: `git pull --rebase --autostash`. Never `git push --force`.
- Work on a branch and open a pull request against `main`. A person with the role merges it, with a merge commit.
- No secrets, ever: never read, print or commit `.env` files, keys or tokens; never use `--no-verify`.
- No `rm`, no `git rm`: move with `git mv`, mark retired.
- Every commit carries the lab's two trailer lines
  ([`my-template/AGENT-SYNC/README.md`](https://github.com/drasticstatic/my-template/blob/main/AGENT-SYNC/README.md)).
