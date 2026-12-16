# Personal profile repository

## Audience and content

This is James Richardson's personal GitHub profile. Write for technical peers
and founders who want to understand his background, interests, and judgment.

`README.md` is the authored source for the profile. Preserve its breadth across
financial infrastructure, technical leadership, and open systems. Keep the
profile compact; replace repetition before adding sections. Tool showcases
belong on the Emergent Labs profile.

The personal [voice](https://jamesernet.com/lib/voice-and-style/) is maintained
in the website repository. The [personal context](https://github.com/jamesernet/agent-harness/blob/main/brand/about-me.md)
remains in agent-harness. Consult them for content changes; this README is
written for GitHub rather than synchronized with the personal website.

Check organization descriptions against their public pages. Describe current
work precisely; regulatory status, licenses, customers, and outcomes need
explicit public support.

## Visuals

The profile does not require a graphic. Add one only when it communicates
something specific that the prose cannot. Read the harness visualization
standard before introducing a visual, keep editable sources and provenance
with it, and inspect GitHub rendering at desktop and mobile widths.

## Work tracking and checks

[GitHub Issues](https://github.com/jamesernet/jamesernet/issues) holds briefs
and handoffs. Issue [#3](https://github.com/jamesernet/jamesernet/issues/3) tracks
the profile refresh; [#2](https://github.com/jamesernet/jamesernet/issues/2)
tracks harness alignment. Working notes and rendered review previews stay local.

Run the repository check with Python 3.11 or newer:

```sh
python3 scripts/check-profile.py
```

Also run `repo diff .` with the installed agent-harness command. A fresh clone
needs the harness's managed Git hooks installed locally; follow its
[adoption instructions](https://github.com/jamesernet/agent-harness/blob/main/docs/adoption.md).
The checker validates source files. GitHub rendering and external link checks
are separate verification steps.
