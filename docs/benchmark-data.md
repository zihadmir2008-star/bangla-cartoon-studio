# Benchmark Data

Measured evidence behind the defaults in `SKILL.md` and `references/01-reference-deconstruction.md`. Snapshot date: 20 December 2026. Two reference videos and the public catalog of the channel that published them.

> These are observational measurements of published works, used for commentary and craft analysis. No reference video, frame, thumbnail, audio, script, or character asset is redistributed in this repository.

## 1. Portfolio Snapshot

Source: public channel catalog, 32 uploads, rounded view counts.

| Metric | Value |
|---|---:|
| Subscribers | ~33.4K |
| Uploads | 32 |
| Total views (sum of rounded counts) | 23,494,900 |
| Long-form uploads (>10 min) | 28 |
| Long-form average runtime | 22.1 min |
| Longest upload | 30:29 |
| Shortest story upload | 13:49 |
| Median views per upload | 294,000 |
| Mean views per upload | 734,216 |
| Top 5 share of views | 61.7% |
| Story uploads' share of views | 99.4% |

### Top uploads (by views)

| Upload date | Title (abridged) | Runtime | Views |
|---|---|---:|---:|
| 2026-11-13 | Nishidanga's bamboo grove / three knocks at night | 14:42 | 4,955,654 |
| 2026-11-28 | Jhilik's mother returns (kingfisher mother, four chicks, fox) | 26:51 | 3,307,926 |
| 2026-11-12 | The skinny potter who outwitted tiger, bear, and crocodile | 16:00 | 2,757,478 |
| 2026-11-15 | The greedy aunt who stole the poor man's pumpkin | 26:58 | 1,898,399 |
| 2026-11-11 | The clever fox caught in his own trap | 20:58 | 1,838,629 |
| 2026-11-24 | Fox teacher's failed exam | 18:56 | 1,717,265 |
| 2026-11-20 | Tuntu's flute and three forest dangers | 13:48 | 871,934 |
| 2026-12-04 | Mother dove caught in a trap | 27:15 | 804,397 |
| 2026-12-18 | **Reference 2:** The invisible passenger at midnight | 15:54 | 70,317 (2 days) |
| 2026-12-17 | **Reference 1:** Doel's mother returns | 24:41 | 407,322 (3 days) |

Upload cadence: the channel began with kids' learning uploads (roughly 2K–124K views), then pivoted to long-form stories on 11 November 2026 and published near-daily through 18 December 2026.

## 2. Reference Files

| Property | Reference 1 — Fable | Reference 2 — Folk Horror |
|---|---|---|
| Video ID | `d9iIDyBMQIA` | `pnkgtgEilWY` |
| Title | দোয়েল মায়ের ফেরা (Doel's Mother Returns) | রাত বারোটার অদৃশ্য যাত্রী / শেষ ভ্যান (The Invisible Passenger at Midnight / The Last Van) |
| Publish date | 2026-12-17 | 2026-12-18 |
| Duration | 1,480.24 s (24:40.24) | 953.77 s (15:53.77) |
| Views / likes | 407,322 / 1,513 | 70,317 / 240 |
| Container | MP4 (isom), ~656 kbps total | MP4 (isom), ~681 kbps total |
| Video | H.264, 1280×720, 30 fps, ~524 kbps | H.264, 1280×720, 30 fps, ~549 kbps |
| Audio | AAC-LC stereo, 44.1 kHz, 128 kbps | AAC-LC stereo, 44.1 kHz, 128 kbps |
| Size | 121.4 MB | 81.2 MB |

## 3. Editing Rhythm

Two independent methods were used. The analysis numbers below use **Method A** (half-second HSV histogram distance, 8×4×4 bins, Bhattacharyya distance > 0.45, events merged within 1.5 s). The QA script uses **Method B** (10 fps 320p proxy, PySceneDetect ContentDetector threshold 40, min scene length 10 frames), which is faster but slightly more sensitive.

### Method A — analysis numbers

| Threshold (Bhattacharyya distance) | Fable cuts | Fable /min | Fable median shot | Horror cuts | Horror /min | Horror median shot |
|---|---:|---:|---:|---:|---:|---:|
| 0.35 | 289 | 11.7 | 3.5 s | 181 | 11.4 | 4.0 s |
| 0.45 | 230 | 9.3 | 4.5 s | 137 | 8.6 | 4.5 s |
| 0.55 | 184 | 7.5 | 5.0 s | 94 | 5.9 | 6.2 s |

**Method A at 0.45 — detailed**

| Metric | Fable | Horror |
|---|---:|---:|
| Cuts | 230 | 137 |
| Cuts per minute | 9.3 | 8.6 |
| Median shot | 4.5 s | 4.5 s |
| Mean shot | 6.4 s | 6.9 s |
| 90th-percentile shot | 14.0 s | 14.0 s |
| Longest hold | 43.0 s | 33.0 s |
| First minute cut rate | 12.0 /min | 10.0 /min |
| First 12 cut times (s) | 2.5, 5.0, 9.0, 11.5, 14.0, 19.0, 27.5, 39.5, 41.5, 45.0, 50.0, 54.0 | 6.5, 8.5, 10.5, 14.0, 24.0, 39.0, 41.5, 43.5, 53.5, 58.0, 62.5, 71.0 |

**Cuts per minute by window (Method A, threshold 0.45)**

| Window | Fable | Horror |
|---|---:|---:|
| 0–1 min | 12.0 | 10.0 |
| 1–3 min | 10.0 | 9.5 |
| 3–5 min | 6.5 | 9.0 |
| 5–10 min | 9.4 | 8.8 |
| 10–15 min | 10.2 | 7.6 |
| 15–20 min | 8.2 | — |
| 20–24.7 min | 9.9 | — |

### Method B — `qa_video.py` proxy numbers

| Metric | Fable | Horror |
|---|---:|---:|
| Scene count | 279 | 121 |
| Cut rate | 11.3 /min | 7.6 /min |
| Median shot | 3.4 s | 4.5 s |
| Mean shot | 5.3 s | 7.9 s |
| p90 shot | 11.0 s | 17.2 s |
| Max shot | 61.3 s | 55.8 s |

Method B is tuned for automated QA, not editorial analysis. It flags more short visual changes in the bright, busy fable and fewer slow cross-fades in the horror film. The QA pass band (7.0–12.0 cuts/min, 3.2–5.5 s median) accommodates both.

### Title card timing

- Both references cut to the title card at **14.0 s**.
- Fable: title holds from 14.0 s to ~19.0 s (~5 s).
- Horror: title holds from 14.0 s to ~24.0 s (~10 s, with the moonlit bridge still animating).

## 4. Motion

Method: 4 fps, 160×90 grayscale, mean absolute frame difference. Thresholds: cut-like >18, active 1.0–18, subtle 0.2–1.0, near-static ≤0.2.

| Metric | Fable | Horror |
|---|---:|---:|
| Samples | 5,921 | 3,815 |
| Cut-like frames | 11.71% | 6.58% |
| Active frames | 83.80% | 84.10% |
| Subtle frames | 4.30% | 8.80% |
| Near-static frames | 0.20% | 0.50% |
| Diff p10 / p25 / p50 / p75 / p90 | 1.56 / 2.79 / 4.81 / 8.56 / 20.98 | 1.04 / 1.66 / 2.95 / 4.94 / 9.54 |
| Diff p95 / p99 | 35.67 / 55.34 | 24.39 / 44.86 |

Near-static share never reaches 2% in any 2-minute bucket. The films are never slideshows: camera moves, rain, water, foliage, and small character motion keep the frame alive even in dialogue scenes.

## 5. Colour and Luminance

Method: RGB frames sampled every 3 s, resized to 160×90.

| Metric | Fable | Horror |
|---|---:|---:|
| Mean luma (max RGB channel, 0–255) | 177.9 | 127.1 |
| Mean saturation | 46.6% | 52.2% |
| Mean R / G / B | 121.1 / 147.5 / 135.7 | 91.1 / 94.1 / 91.8 |
| Dominant palette at 45% mark | Deep slate `#4b4b63`, blue `#356abf`, greens `#297445` / `#529a4e` / `#3e8b46` | Navy `#0e2461`, river blue `#325bad`, ink blue `#17378b`, shadow `#293437` |

The fable is brighter and green/blue-dominant; the horror film is darker, more saturated, and navy-dominant. The fable's 45% sample lands in a night/storm scene, which is why slate appears in its palette; its overall luma remains high because daylight scenes dominate the rest of the film.

### Fable luma / saturation by 2-minute bucket

| Window | Luma | Saturation |
|---|---:|---:|
| 0–2 min | 160 | 49% |
| 2–4 min | 183 | 43% |
| 4–6 min | 184 | 49% |
| 6–8 min | 160 | 45% |
| 8–10 min | 163 | 52% |
| 10–12 min | 146 | 47% |
| 12–14 min | 189 | 45% |
| 14–16 min | 187 | 54% |
| 16–18 min | 181 | 51% |
| 18–20 min | 204 | 42% |
| 20–22 min | 186 | 44% |
| 22–24 min | 187 | 41% |
| 24–24.7 min | 195 | 45% |

### Horror luma / saturation by 2-minute bucket

| Window | Luma | Saturation |
|---|---:|---:|
| 0–2 min | 128 | 55% |
| 2–4 min | 132 | 50% |
| 4–6 min | 128 | 54% |
| 6–8 min | 133 | 52% |
| 8–10 min | 140 | 53% |
| 10–12 min | 105 | 52% |
| 12–14 min | 109 | 49% |
| 14–15.9 min | 143 | 53% |

The horror film's luma drops sharply in the storm/old-ghat section (10–14 min), then lifts for the dawn resolution.

## 6. Audio

Method: FFmpeg `ebur128=peak=true`; `silencedetect=noise=-38dB:d=0.8`; 1-second RMS contour from `astats`.

| Metric | Fable | Horror |
|---|---:|---:|
| Integrated loudness | −16.4 LUFS | −16.3 LUFS |
| Loudness range (LRA) | 3.7 LU | 3.1 LU |
| True peak | −0.2 dBTP | +0.1 dBTP |
| 1-second RMS mean | −19.7 dBFS | −18.8 dBFS |
| 1-second RMS standard deviation | 0.4 dB | 0.2 dB |
| Silence gaps ≥0.8 s at −38 dB | 0 | 0 |

**Interpretation:** the sound bed is continuous and heavily controlled. There is no dead air, but the loudness range is narrow and the true peak reaches full scale. The studio target improves this: −14.0 LUFS integrated, 5–7 LU range, ≤ −1.0 dBTP, still with no dead air.

## 7. Narration Density

Method: Bengali speech recognition in ~24 s energy-aligned chunks (Google Speech Recognition, `bn-IN`), cross-checked against descriptions and frame review. Word counts are whitespace-separated ASR tokens; treat as approximate (±5–10%).

| Metric | Fable | Horror |
|---|---:|---:|
| Spoken tokens | 1,950 | 810 |
| Characters (no spaces) | 7,995 | 3,381 |
| Runtime | 24.67 min | 15.90 min |
| Tokens per minute | 79.1 | 50.9 |
| Characters per minute | 324.1 | 212.6 |

The fable's narration density falls to ~37.5 tokens/min in the final two minutes (song/flight montage). The horror film stays between ~34.5 and ~71 tokens/min per 2-minute bucket, with the slowest section in the reveal/aftermath.

## 8. Thumbnail and Packaging Observations

From the 12 most-viewed thumbnails at snapshot (not reproduced here):

- **Two-line Bengali title** dominates the upper-left or top-center, with 4–8 words total, heavy display lettering, bright yellow/white fill, dark outline, and a red keyword.
- **One hero face with large eyes** is usually on the right; the threat or object is on the left.
- **Fable thumbnails** use saturated greens, sky blue, and gold; recurring motifs include cages, storms, tigers, and a small hero facing a bigger threat.
- **Folk-horror thumbnails** use deep navy/green, glowing eyes, a pale ghost, or a moonlit location; red title text carries the warning.
- **Circular insets** appear on several thumbnails, showing a second reaction, object, or clue.
- **Titles** combine a specific hook, an emotional question, and a format tag (`বাংলা কার্টুন ২০২৭`, `Bangla Cartoon Story 4k`, `Bangla Bhuter Golpo 2027`).
- **Branding mismatch:** avatar, banner, and About still describe a kids' learning channel, while story videos produce 99.4% of views.

## 9. Story Structure Data (Paraphrased)

### Fable reference

- Cold open (0–14 s): vulnerable chicks + storm + predator eyes.
- Title at 14 s.
- Setup (0:19–3:05): helper gives away his nest; doorway size negotiated and foreshadowed; eggs laid.
- Bond and threat (3:05–6:10): chicks hatch, mother flies for food, crow and fox circle, storm builds.
- Disruption (6:10–7:00): mother swept downriver, cannot fly.
- Parallel journeys (7:00–13:40): mother shelters with fisherman and learns wing-drying; helper feeds chicks and defeats a fox trick.
- Second trial (13:40–15:30): crow attacks; small doorway saves chicks.
- Clever turn (15:30–18:05): hollow palm trunk used as a drum; sound carries upstream; mother hears.
- Climax (18:05–20:55): three predators attack together; village birds and a “ghost” ruse win.
- Reunion and moral (20:55–24:40): mother returns, chicks learn to fly, closing song, moral, CTA.

### Horror reference

- Cold open (0–14 s): midnight bridge, empty van grows heavy, warning not to look back.
- Title at 14 s.
- Rule and world (0:24–2:00): one road, one old bridge, “never look back” rule, no known author.
- Breach (2:00–2:43): pedals stop mid-bridge; cold breath; wet seat; betel quid.
- Clue and fear (2:43–3:27): father panics at the betel quid and tells him to leave it at the bridge.
- Father's wound (3:27–5:00): father quit driving after one night 28 years ago, on the hero's birth night.
- Dream and mirror (5:00–6:39): mother's voice says she is coming; mirror reveals the old woman; she asks to be taken to Idris's house.
- Identity and point-of-view flip (6:39–7:52): passenger is the hero's mother, a midwife who died on his birth night; father looked back, van overturned, he lied that she ran away, and invented the rule so someone would one day carry her home.
- Race and arrival (7:52–11:00): storm floods roads; wife in labour; ghost tells him not to look back; she delivers the baby and disappears.
- Dawn and confession (11:00–14:50): nurse asks about the old woman; father confesses; baby named after the mother; fear leaves the bridge.
- Poignant echo and CTA (14:50–15:54): rule reframed; “সমাপ্ত” and subscribe card.

## 10. Reproducibility

Raw analysis files (not committed): extracted mono 16 kHz audio, scene/histogram JSON, motion JSON, contact sheets, transcript JSON. To reproduce key measurements on any video:

```bash
# Container and stream specs
ffprobe -v error -show_entries format=duration,size,bit_rate:stream=codec_name,codec_type,width,height,r_frame_rate,channels,sample_rate -of json input.mp4

# Loudness and true peak
ffmpeg -hide_banner -nostats -i input.mp4 -vn -af ebur128=peak=true -f null -

# Silences
ffmpeg -hide_banner -nostats -i input.mp4 -vn -af silencedetect=noise=-38dB:d=0.8 -f null -

# Full automated QA (loudness, silence, motion, proxy shot rhythm, optional contact sheet)
python scripts/qa_video.py --input input.mp4 --lane fable --out qa_report.md --json qa_report.json
```

## 11. Caveats

- View counts are rounded by the platform and change over time; this is a single snapshot.
- Cut counts depend on detector thresholds and are a rhythm proxy, not an editor's EDL.
- ASR word counts are approximate and exclude non-speech audio; narration density should be treated as a planning range.
- The two references are 720p downloads. Higher-resolution masters may exist; visual craft judgments are based on the 720p files.
- No listening test was performed; audio observations are limited to measurable structure and spectral/level behavior.
