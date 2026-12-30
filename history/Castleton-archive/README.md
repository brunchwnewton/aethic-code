# Lord Castleton at Pajiba · Reader and editing kit

**Publish only what is inside public/, index.html and share.jpg.** Keep the ZIP, the editorial folder and this guide off the web server.

## How to use this edition

1. Review the page locally by opening public/index.html. The guide uses the published byline. Ask the writer if he likes the selection and the proposed host. A personal domain can suggest a family connection even when the page itself does not mention one.
2. If approved, put index.html and share.jpg from public/ in a folder /castleton/ on your site. The picture is the preview that appears when somebody sends the link. Test on desktop and mobile. The illustration, index and scripts are embedded. The original articles require internet access. Search runs locally. Article links ask the browser to omit the referring page address.
3. Each selected scene and joke has a permalink. Right-click or long-press Permalink to copy a link to that part of your hosted guide. Clicking the heading opens the original at Pajiba. Some browsers ignore text fragments, so there is a short Find phrase for each passage.
4. Try /castleton/#naughty-list for comic dialogue, /castleton/#murph for prose and /castleton/#farmer-in-the-reach for a dramatic scene. The other sections use #trip, #picks, #thrones, #moments, #catalogue and #about. The web page keeps punchline notes closed until readers ask for them.
5. Printing includes all matching results in browsers supporting print events. Filter the index first if you only want a few entries. With JavaScript off, the full list and original links remain available.

## Keep the working materials separate

The editorial folder contains the private critical letter and annotated list, a mixed-order ballot for voluntary reader feedback, and the sources used to rebuild the page. The ballot collects nothing automatically. Keep submissions, correspondence, agreements, family records and private drafts entirely outside this kit, including the CSV. The website builder does not need any of that material. Everything typed into the catalogue or passage lists should be suitable for public view.

This is an independent reader with editorial introductions, a short quotation and links to published writing. Secure permission from the relevant rights holders before reproducing full articles or images. Save the original link and date for any proposed testimonial and check the wording, attribution and consent before featuring it.

## Updating the guide

Keep the two folders beside one another. In the extracted archive folder, run `python3 editorial/build.py` with Python 3.9 or newer. On Windows, `py -3 editorial/build.py` also works with the Python launcher. No dependencies or internet access are needed. The script recreates public/index.html, editorial/Castleton-reading-notes.md and editorial/readers-ballot.md. It checks for stray items in public/ before writing the HTML. If it stops, inspect that folder before trying again. Never copy the whole kit to a public folder.

| Source inside editorial/ | Editing convention |
| --- | --- |
| catalogue.csv | UTF-8, one row per article. LC001 through LC328 follow the supplied list. Four are collaborations. DR001 is the extra Dustin Rowles piece. Dates come from Pajiba bylines. Topics and selections are editorial choices. Preserve stable IDs, full HTTPS publisher URLs and YYYY-MM-DD dates. |
| reading.txt | One entry per joke in ranked order. Separate the six fields with vertical bars. Use a permanent lowercase link name, numeric LC ID, label, heading, Find phrase and commentary. Keep existing link names when reordering. |
| thrones.txt | Same six fields, in reading order. Link names must be unique across both lists. Update the shortcuts in the page template if you remove a featured scene. |
| page.html | HTML template, introductory copy, local styles and scripts. Keep placeholders between double at signs. |
| buick.svg | Original cover illustration, embedded during the build. |
| editors-note.md | Opening essay for the private letter. Check the counts if the list changes. |

The URL column points to the article. The original_url column preserves the supplied form, including three addresses with doubled slashes. The alternate_title field records selected differences between Pajiba’s archive and page titles. To replace a pick, transfer the collection and position and add its display title, form and note. Maintain three selections each for comedy, prose and screen and three road entries. To change the featured quote, update its ID in the builder and its wording, credit and date in the template.

## Changes on December 30, 2026

Made by Claude (Opus 5.6) in ChatGPT's second version. The arrow after a title stays on the line of its last word. The page has an icon, its address at aethus.org/castleton/ and a preview picture made from the Buick. "First ballot" is "First ranking", since nobody has voted yet. The note to No. 8 says that he would have to dig for the screwdriver, as the article has it. About this reader says that the introductions, the illustration and the rankings were made with ChatGPT. The page was then tested in a browser at four widths, with its search, filters, buttons and permalinks. Nine of the featured pieces were compared with the originals at Pajiba: The live dispatch, The addendum, The Zone, Ode to a Little Bag of Lights and Fuses, The Judge of the Tobacco Valley, The Ballad of the Home Phone, the Christmas article, NFL Week One and The Spoils of War. The rest rests on ChatGPT's reading.
