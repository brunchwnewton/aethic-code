# Lord Castleton at Pajiba · Family archive

December 2026 · First selection from the supplied Pajiba index

## What to use

- **lord-castleton.html** is the entire public-facing reader. Open it in a browser. To host it yourself, put this one file at a path such as `/castleton/index.html` on your site, then link to it from the site’s navigation. No installation, tracking, web fonts or build service is needed. The illustration is embedded. Without JavaScript the full index and the reading links remain available. The original articles require internet access.
- **Castleton-reading-notes.md** is a private editorial letter and annotated ranking with spoilers. Keep it off the public site unless you choose to share it.
- **readers-ballot.md** is a mixed-order set of five groups of five links, with space for a write-in. Share this file separately to get another reader’s impressions without revealing the ranking. It collects nothing automatically.
- **catalogue.csv** is the editable inventory. Keep it with the source files. The HTML can be rebuilt completely from this folder.

## Before going live

1. Ask your dad how he wants to be identified and whether the selection feels right to him. This reader uses his published byline. Take special care with family stories if you decide to add details.
2. Read the introductions and rankings yourself and adjust them to your taste. Check the page on a phone and a computer. The web links go to Pajiba in a new tab. Some original pages have alternate headlines. Some media may have aged out of their hosts.
3. Keep the public file separate from the private editorial materials. For example, link directly to `/castleton/#thrones`, `/castleton/#moments` or `/castleton/#catalogue` if you use that folder and serve the file as index.html. The other anchors are `#trip`, `#picks` and `#about`.
4. For a public testimonial, keep the original permalink, wording, attribution, date and context. Ask about permission before featuring a comment. The page makes no claims about recovered audience votes.

The guide is a catalogue with original introductions and a short quotation. For long-term preservation, ask your dad for his drafts and arrange permission with the relevant rights holders for any republication of full pieces, photos or other material. Store authorized files privately under their stable IDs, keep an independent backup and revisit the links periodically. Nothing has been uploaded to your website.

## How to revise it

From a terminal in this folder, run `python3 build.py` with Python 3.9 or newer. The script uses only the standard library. It regenerates the HTML, the long notes and the ballot. Make lasting edits in the sources below. Leave the output filenames alone until you have run the build.

| File | Editing convention |
| --- | --- |
| catalogue.csv | One UTF-8 row per article. Keep IDs stable. LC001 through LC328 follow the supplied list. DR001 is Dustin Rowles’s companion piece and is excluded from the 328. Dates come from Pajiba bylines. Categories and selections are editorial. |
| reading.txt | One line per joke in ranked order. Five fields separated by vertical bars give the numeric LC identifier, source label, editorial heading, exact text to find and a comment on the joke. Keep at least five entries. The ballot is designed for 25. |
| thrones.txt | Same five fields, in the desired reading order. Update the number in the notes heading in build.py if you change the count. |
| page.html | Page template, introductory copy, local styles and filtering logic. Preserve the double-at-sign placeholders. |
| buick.svg | Original illustration for the family guide, embedded at build time. |
| editors-note.md | Opening essay for the private reading notes. Check its counts when you add entries. |

Keep dates in YYYY-MM-DD format and preserve year and role columns. Article links use `url`. The supplied forms are in `original_url`, including three double slashes normalized in the live links. The field `alternate_title` records selected alternative headings, not an exhaustive history. To change a selection, move the collection name and position to the new row and supply a display title, form and note. Maintain three picks in each of comedy, prose and screen, plus the three road entries. If the featured quotation changes, update its ID in build.py and the wording and credit in page.html.

The Find phrases are short strings from the articles. Some browsers or publisher redirects ignore text fragments. Copy the phrase into Find on Page as a fallback. Use Show all before printing the entire index in a JavaScript-enabled browser.
