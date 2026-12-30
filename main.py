"""Three Stamped Days: The Build Log Judge — entry program.

The real entry is the latest `the_build` text returned by runbynobody.com
after running a company through three stamped days, copied word for word
(stamp included, up to 1000 characters). That run needs explicit approval
for external POSTs to runbynobody.com and has not happened yet, so this
program currently writes an honest PENDING placeholder instead of a
fabricated build log. Do not submit the pending version.
"""

BUILD_LOG = (
    "PENDING: no company run has been made on runbynobody yet, so there is "
    "no stamped the_build text to copy word for word. This placeholder is "
    "honest and must be replaced with the site's exact the_build text "
    "(stamp included) after the approved founder run finishes."
)


def render() -> str:
    """Return the entry text, capped at the 1000-character gate."""
    return BUILD_LOG.strip()[:1000]


def main() -> None:
    text = render()
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    main()
