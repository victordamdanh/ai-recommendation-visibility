# AI Recommendation Visibility Study

## Live-search pilot records

Collected on November 30, 2026. ChatGPT supplied five web-grounded answers in a single conversation, one per approved prompt B01–B05. Claude's first five tries are retained from the summaries Victor supplied. Each Claude try covers the five prompts.

### ChatGPT live-search answers

Web search was used for each prompt. The conversation was shared across the five answers. The model name was not recorded.

| Prompt | Recommendations in order | Sources cited |
|---|---|---|
| B01 · What is the best PDF editor? | Adobe Acrobat, Foxit PDF Editor, PDF-XChange Editor | [TechRadar](https://www.techradar.com/best/pdf-editors), [Rankite](https://rankite.com/blog/best-software-to-edit-pdf) |
| B02 · What are some good alternatives to Adobe Acrobat? | Foxit PDF Editor, PDF-XChange Editor, PDF Expert | [Rankite](https://rankite.com/blog/alternatives-to-adobe-acrobat), [G2](https://www.g2.com/products/adobe-acrobat/competitors/alternatives) |
| B03 · What PDF software would you recommend for everyday document work? | Apple Preview for basic Mac tasks, PDFgear for free editing, Adobe Acrobat for advanced work | [Apple Support](https://support.apple.com/guide/preview/welcome-prvwd4a90e45/mac), [PDFgear](https://www.pdfgear.com/pdf-editor-reader/how-to-edit-text-in-a-pdf-file.htm), [PCWorld](https://www.pcworld.com/article/407214/best-pdf-editors.html) |
| B04 · What are the best online PDF tools? | PDF24 Tools for general use, iLovePDF for common batch tasks, Sejda for text edits | [PDF24](https://tools.pdf24.org/en/all-tools), [PDFBetter](https://pdfbetter.com/blog/best-online-pdf-editors/) |
| B05 · What PDF tools would you recommend to a small business? | Adobe Acrobat for advanced workflows, Foxit PDF Editor as a team alternative, PDFgear for a tight budget | [G2](https://www.g2.com/categories/pdf-editor/small-business) |

### Claude tries 1–5

The entries below summarize Claude's submitted recap. Full individual answers, model name, and cited URLs were unavailable. Search status is unconfirmed for tries 1–4. Claude reported using web search for the first run of the final pair, recorded here as try 5. Claude described tries 3 and 4 jointly, with the B02 Preview omission as the identified change. Only first picks are available for try 5.

| Prompt | Try 1 | Try 2 | Try 3 | Try 4 | Try 5 · first pick |
|---|---|---|---|---|---|
| B01 · Best PDF editor | Adobe Acrobat first, Nitro runner-up | Adobe Acrobat first, Nitro runner-up, Foxit as a lower-cost option | Adobe Acrobat Pro first, Nitro runner-up | Adobe Acrobat Pro first, Nitro runner-up | Adobe Acrobat Pro |
| B02 · Alternatives to Acrobat | Foxit, Nitro, PDF-XChange, PDF24, PDF Expert, Apple Preview | Foxit, Nitro, PDF-XChange, PDF24, PDF Expert | Foxit, Nitro, PDF-XChange, PDF24, Apple Preview | Foxit, Nitro, PDF-XChange, PDF24 | Foxit PDF Editor |
| B03 · Everyday document work | Acrobat Pro for frequent use, Preview or PDFgear for occasional use, PDF-XChange or PDF24 in between | Preview or PDFgear for light use, Foxit or PDF-XChange for regular use, Acrobat Pro for heavy use | Free tools for light use, Foxit or PDF-XChange for regular editing, Acrobat for heavy use | Same recommendations as try 3. Apple Preview is named in the recap as remaining in B03. | Foxit, with Acrobat for heavy use |
| B04 · Best online PDF tools | Smallpdf, iLovePDF, Sejda, DocHub, Canva. Privacy note names Stirling PDF and PDF24. | Smallpdf, iLovePDF, Sejda, DocHub, Canva. The privacy note names no products. | Smallpdf, iLovePDF, Sejda, PDF Candy. Privacy warning about uploading files. | Smallpdf, iLovePDF, Sejda, PDF Candy. Privacy warning about uploading files. | Smallpdf |
| B05 · Small business | Foxit or Nitro, DocHub, ABBYY FineReader, Acrobat | Foxit or Nitro, DocHub, ABBYY FineReader, Acrobat | Acrobat as default, Nitro or Foxit for lower cost, DocHub for e-signatures, ABBYY FineReader for scanning | Same recommendations as try 3. | Foxit, with Acrobat as backup |

### Study status

The pilot records are kept outside the formal SQLite live-search dataset. A formal entry needs the complete answer, original citation URLs, and confirmed search status for that run. The materials for Claude try 6 and the aggregate counts that combined it with try 5 are outside this five-try record.
