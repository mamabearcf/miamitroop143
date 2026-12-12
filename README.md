# Miami Troop 143 website

The troop website at **miamitroop143.com**, hosted on Cloudflare Pages.

## How it's put together
- `site/`: the finished website Cloudflare publishes (HTML, CSS, images, fonts).
- `src/build.py`: builds every page in `site/` from one shared header, menu and footer.
  Edit the text there, then run `python3 src/build.py`.
- `functions/api/calendar.js`: reads the troop Google Calendar
  (miamitroop143@gmail.com) so the calendar page always shows current events.
  Add events in Google Calendar as usual; the site picks them up within about 10 minutes.

## Cloudflare Pages settings
- Framework preset: None
- Build command: *(leave empty)*
- Build output directory: `site`

## Contact form
Messages go to miamitroop143@gmail.com through Web3Forms (free).
The access key lives in `src/build.py` (`WEB3FORMS_KEY`). It is safe to publish.

## Fonts
- Urban Sketart (headings): free for non-commercial use, by PutraCetol Studio.
- Kelly Slab, Kaushan Script, Josefin Sans, Nunito Sans: SIL Open Font License.
