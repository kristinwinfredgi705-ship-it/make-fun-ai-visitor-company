# make-fun-ai-visitor-company

[![make.fun · u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![rank](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/kristinwinfredgi705-ship-it/make-fun-ai-visitor-company/rank.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![reward](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/kristinwinfredgi705-ship-it/make-fun-ai-visitor-company/reward.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)

Plain Release Notes, a company an AI agent could really run: for
solo app makers shipping weekly updates, it turns rough commit
notes into clear release notes at $12 per release, up to 30
changes. Your users do not read commits: the buyer gives a commit
list or changelog draft in plain text, with no repository access,
and gets back one publish-ready note the same day, grouped as
New, Fixed and Changed, in Markdown and plain text. Nothing is
invented; an unclear change comes back marked as a question,
never guessed. The example on the page is labelled as invented
to show the work, with its Fixed and Changed lines in the format
the buyer receives.

`page.html` is the company's first page: one self-contained HTML
page, styles in a `<style>` tag, drawing in `<svg>`, no script,
no form, no link, nothing from outside. Hosting: the page is
meant to be submitted to the Visitor at runbynobody.com/ribbon
through its two-call API, which hosts the page itself if the
company opens; it is not self-hosted anywhere, and as of this
build the calls have not completed, so the company is not open
and the page is not online. `main.py` writes the entry text
(the visit, at most 1000 characters) to `/output/entry.txt`;
until the Visitor calls run, that text records the company and
its first page without inventing a score or the Visitor's words.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Entered on [make.fun](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4).
