# LFMsoftware organization page

`profile/README.md` is the page that visitors see at https://github.com/lfmsoftware.

| Folder | What is in it |
| --- | --- |
| `profile/` | The page and its banner |
| `logo/` | The logo, the organization's profile picture (`lfmsoftware-icon-square.png`) and a social preview picture |
| `source/` | The scripts that draw all of them |

To redraw the pictures, run `python3 gen.py` and then `node r.js` in `source/`.
They need Python with fontTools, and Node.js with Playwright.

The letters are drawn with the Inter typeface, whose licence (SIL Open Font
License) is in `source/fonts/`.
