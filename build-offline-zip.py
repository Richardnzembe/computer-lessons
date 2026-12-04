"""Build the downloadable offline copy of the course site.

Run from the repository root:

    python build-offline-zip.py

The ZIP contains the complete site (pages, CSS, JavaScript, images, PDFs and
offline quizzes) with the files at the top level, so unzipping it and opening
``index.html`` is enough. The download buttons on the home page are rewritten
to an "already offline" state inside the ZIP so the offline copy has no broken
self-references.
"""

from __future__ import annotations

import os
import zipfile

ZIP_NAME = "dalswin-computer-lessons-offline.zip"
INCLUDE = [
    "index.html",
    "README.md",
    "build-offline-zip.py",
    "classroom",
    "week-01",
    "week-02",
    "assets",
]

ONLINE_BUTTON = """            <a class="btn btn-ghost-light" href="dalswin-computer-lessons-offline.zip" download>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M5 21h14"/></svg>
              Download for offline use
            </a>"""

OFFLINE_BUTTON = """            <span class="btn btn-ghost-light" aria-disabled="true">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>
              Offline copy &mdash; ready to use
            </span>"""

ONLINE_FOOTER_LINK = (
    '        <li><a href="dalswin-computer-lessons-offline.zip" download>'
    "Download site for offline use (ZIP)</a></li>"
)
OFFLINE_FOOTER_LINK = "        <li><span>Offline copy &mdash; already downloaded</span></li>"


def offline_index(html: str) -> str:
    if ONLINE_BUTTON not in html or ONLINE_FOOTER_LINK not in html:
        raise SystemExit(
            "Could not find the offline download links in index.html. "
            "Update build-offline-zip.py before rebuilding."
        )
    return html.replace(ONLINE_BUTTON, OFFLINE_BUTTON).replace(
        ONLINE_FOOTER_LINK, OFFLINE_FOOTER_LINK
    )


def main() -> None:
    root = os.path.dirname(os.path.abspath(__file__))
    zip_path = os.path.join(root, ZIP_NAME)

    with open(os.path.join(root, "index.html"), encoding="utf-8") as fh:
        index_html = offline_index(fh.read())

    if os.path.exists(zip_path):
        os.remove(zip_path)

    count = 0
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for item in INCLUDE:
            source = os.path.join(root, item)
            if not os.path.exists(source):
                raise SystemExit(f"Missing item: {item}")

            if os.path.isfile(source):
                if item == "index.html":
                    archive.writestr(item, index_html)
                else:
                    archive.write(source, arcname=item.replace(os.sep, "/"))
                count += 1
                continue

            for base, _dirs, files in os.walk(source):
                for filename in files:
                    full = os.path.join(base, filename)
                    relative = os.path.relpath(full, root).replace(os.sep, "/")
                    archive.write(full, arcname=relative)
                    count += 1

    size_mb = os.path.getsize(zip_path) / 1024 / 1024
    print(f"Built {ZIP_NAME}: {count} files, {size_mb:.2f} MB")


if __name__ == "__main__":
    main()
