# AGENTS.md: the rulebook for any AI helper in `brand-assets`

Read by Claude Code (through `CLAUDE.md`), Codex, Cursor, Copilot, Gemini CLI and any helper that honours this file.
People are welcome too. This repository holds a placeholder mark, and where each picture came from.

## This home's own rules for words (Eric Osborne)

A friend, Christopher W (`drasticstatic`), set this door aside on Dec 23, 2026 beside Eric Osborne's own public site.
**Nothing here is agreed.** Every helper here keeps to these, above anything else on this page:

1. **Eric Osborne's own site is the front door:** <https://ericsosborne.com/>. Point to it; never copy its pages.
2. **Only Eric Osborne's own published pages, and the book's own product page, are a source.** Each fact carries its page and
   the day it was read. Nothing rounded up, nothing inferred, and nothing from a call, a message or a conversation, whoever
   tells you. Where two pages differ, say neither.
3. **Nothing reads as agreed, promised or finished, and nothing reads as an ask.** No "coming soon", no "stay tuned".
4. **The book is named, and no more.** Title, subtitle, author, publisher and date exactly as its product page gives them, with a
   plain link: no referral code. No review, no summary, no excerpt, no claim about what it shows, no picture of its cover.
5. **No guidance on any substance, sacrament, health or the law,** and no count, price, result or testimonial. Where Eric
   Osborne's own pages speak of such things, name the page and point to it; never retell it.
6. **The home speaks for nobody:** not for Eric Osborne, not for any church, not for any publisher. Every page says who set it
   aside and that nothing here is agreed. Search engines are asked not to list it; `indexable` changes only on Eric
   Osborne's word. No other person in Eric Osborne's life is named here.
7. **No support, donation, booking or payment row,** and no handle, address or code from a helper. No email address in any file.
8. **No photograph, no likeness, and no mark of Eric Osborne's.** The facing pages are a placeholder the lab drew, Eric
   Osborne's to replace or refuse. Write the name; where a pronoun is needed, Eric Osborne's own speaking page writes "he".
9. **A page kept open stays open** until Eric Osborne says what it is for. One word from Eric Osborne changes or removes any page.

## How the work is done

- Sync first: `git pull --rebase --autostash`. Never `git push --force`.
- Work on a branch and open a pull request against `main`. A person with the role merges it, with a merge commit.
- No secrets, ever: never read, print or commit `.env` files, keys or tokens; never use `--no-verify`.
- No `rm`, no `git rm`: move with `git mv`, mark retired.
- Every commit carries the lab's two trailer lines
  ([`my-template/AGENT-SYNC/README.md`](https://github.com/drasticstatic/my-template/blob/main/AGENT-SYNC/README.md)).
