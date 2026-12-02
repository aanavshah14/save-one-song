# Save One Song

Pick your favourite song from every year, 1970–2026. Each year has a crate of 10 songs. Reveal them one by one for a 5-second taste, then unlock 10-second clips and save one.

**Choose songs** (`picker.html`, not linked from the game; open it directly) shows the 50 biggest songs released each year, with each year's 15 most-streamed songs on Spotify always included; the rest ranked 70% on all-time Spotify streams (kworb.net) and 30% on Billboard's year-end Hot 100 (which already includes sales and radio). Each song shows the date it was first released, as a single or on an album, whichever came first (Wikipedia), and sits in that year. Tap 10 per year to fill that year's crate; picks save in the browser and the game uses them. Years with fewer than 10 picks are topped up from the highest-ranked songs.

Clips are Apple Music's 30-second previews (no ads), starting at the chorus. Explicit versions where available (via Deezer when Apple only has the clean edit). Covers: the original album art, or the single's art if the song wasn't on an album.

**Trim clips** (`trim.html`, also unlinked) shows every song's 30-second preview as a waveform; drag the window to choose the part the game plays.

Data: `data/songs50.json`. Rebuild with `cd data && python3 build.py && mv index.html trim.html ..`.
