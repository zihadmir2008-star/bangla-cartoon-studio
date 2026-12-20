# 01 · Reference Deconstruction

Evidence base for the skill: two long-form reference videos and a snapshot of the 32-video channel that published them, captured on 20 December 2026. The goal is not to clone a channel. It is to isolate the repeatable craft decisions behind its breakout videos, separate what works from what merely happens to be there, and set a higher quality bar.

## 1. Method and Confidence

| Layer | What was measured |
|---|---|
| Portfolio | Channel catalog (32 uploads), titles, durations, rounded view counts, upload dates for top and recent videos, channel description, banner, avatar, and 12 top thumbnails |
| Video files | Container and stream metadata via `ffprobe`; 1280×720, 30 fps, H.264, AAC stereo 44.1 kHz for both references |
| Editing rhythm | Half-second color-histogram distance across each full video, merged within 1.5 s; cross-checked with FFmpeg scene detection and half-second frame strips |
| Motion | Mean absolute frame difference at 4 fps on 160×90 grayscale frames; classified as cut, active, subtle, or near-static |
| Color | RGB/HSV sampling every 3 s; mean luma, saturation, channel means; k-means palette at the 45% mark |
| Audio | EBU R128 integrated loudness, loudness range, true peak; 1-second RMS contour; silence detection at −38 dB for ≥0.8 s; spectrograms |
| Story | Bengali speech recognition over 24 s energy-aligned chunks, cross-checked with descriptions, title cards, and frame review |

**Confidence notes.** Cut counts are a rhythm proxy, not a human editor's cut list: fast motion, lightning, and match cuts can register as visual changes. ASR is approximate on names and dialect; story summaries below are paraphrased and should be treated as editorial reading, not verbatim quotes. Loudness and motion numbers are direct measurements. No listening panel was used, so claims about sound are limited to measurable structure (continuity, level, dynamic range) and what the spectrograms show.

Raw tables and reproducibility notes: [`docs/benchmark-data.md`](../docs/benchmark-data.md).

## 2. Channel Snapshot

| Metric | Value |
|---|---|
| Channel | Learn With Roza Moni (`@LearnWithRozaMoni`) |
| Subscribers at snapshot | ~33.4K |
| Uploads | 32 |
| Lifetime views (rounded catalog sum) | ~23.49 million |
| Long-form story uploads (>10 min) | 28 |
| Average long-form runtime | 22.1 min (range 13:49–30:29) |
| Median views per upload | ~294K |
| Top 5 videos' share of views | 61.7% |
| Story uploads' share of views | 99.4% |

### What happened to the channel

- The channel began as a kids' learning channel: alphabet songs and simple educational cartoons. Those uploads sit between roughly 2K and 124K views.
- From 11 November 2026 it pivoted hard into long-form Bengali animated stories, publishing almost daily through 18 December 2026.
- The pivot produced two breakout formats: **rural folk horror** (the all-time top video, 4.9M views) and **moral animal stories with mother-child separation** (3.3M, 1.8M, 0.8M, 0.7M, 0.4M views across several uploads).
- Views are concentrated: five videos carry almost two-thirds of lifetime views, and the two reference uploads did 407K views in three days and 70K views in two days.

### Top and recent uploads

| Upload date | Title (abridged) | Runtime | Views |
|---|---|---:|---:|
| 2026-11-13 | Nishidanga's bamboo grove / three knocks at night (folk horror) | 14:42 | 4.9M |
| 2026-11-28 | Jhilik's mother returns (kingfisher mother, four chicks, clever fox) | 26:51 | 3.3M |
| 2026-11-12 | The skinny potter who outwitted tiger, bear, and crocodile | 16:00 | 2.7M |
| 2026-11-15 | The greedy aunt who stole the poor man's pumpkin | 26:58 | 1.8M |
| 2026-11-11 | The clever fox caught in his own trap (boiled potato story) | 20:58 | 1.8M |
| 2026-11-24 | Fox teacher's failed exam (chicks and cunning fox) | 18:56 | 1.7M |
| 2026-11-20 | Tuntu's flute and three forest dangers | 13:48 | 874K |
| 2026-12-04 | Mother dove caught in a trap — what happens to three chicks? | 27:15 | 804K |
| 2026-12-18 | **Reference 2:** The invisible passenger at midnight / the last van | 15:54 | 70K in 2 days |
| 2026-12-17 | **Reference 1:** Doel's mother returns | 24:41 | 407K in 3 days |

### Branding mismatch

The banner, avatar, and channel description still present a kids' educational brand ("Learn With Roza Moni — kids learning video", a child portrait avatar, and a banner reading "Educational Video"), while 99.4% of views come from folk-horror and family moral animations. The packaging that actually sells is the thumbnails, titles, and story promise. For a new studio, align banner, avatar, About section, playlists, and end screens with the content lanes from day one.

## 3. Reference 1 — “দোয়েল মায়ের ফেরা” (Doel's Mother Returns)

| Field | Value |
|---|---|
| Video ID | `d9iIDyBMQIA` |
| Published | 17 December 2026 |
| Runtime | 24:41 (1,480 s) |
| Views / likes at snapshot | 407,322 / 1,513 |
| Video | 1280×720, 30 fps, H.264, ~524 kbps |
| Audio | AAC stereo, 44.1 kHz, 128 kbps |
| Lane | Moral animal fable |
| Promise | A mother blown away in a storm must find her way back to three chicks while a woodpecker neighbour keeps them alive. |

### Story spine (paraphrased)

| Time | Beat | What happens |
|---|---|---|
| 0:00–0:14 | Cold open | Storm, three chicks alone in a tree hole, predator eyes in the leaves, a narrator asking who will feed and protect them. No title yet. |
| 0:14–0:19 | Title card | “দোয়েল মায়ের ফেরা” over the tree-hole scene. |
| 0:19–1:15 | Ordinary world | Aerial view of Amtolir village and the great mango tree; woodpecker Thuku taps wood and can tell where insects hide; he spends three days building his own nest. |
| 1:15–1:55 | Inciting incident | Doel mother Shisu's nest in a broken pot is flooded; she has nowhere to lay eggs. Thuku gives her the nest he built for himself. |
| 1:55–3:05 | Setup and foreshadow | Comic negotiation over the doorway size: small enough to keep a crow's head out, just right for the mother. Thuku predicts the small door will one day save many lives. Three eggs are laid. |
| 3:05–4:20 | Bond and threat | Three chicks hatch with distinct personalities: food-loving Putu, timid Chutu, tiny brave Chhoton. Shisu flies off for food. Crow leader Kaloo hears them and waits; fox Kheku schemes below. |
| 4:20–6:10 | Escalation begins | Tinku, a tiny bold flycatcher, befriends the family. Shisu searches for green caterpillars as a kalbaishakhi storm builds. |
| 6:10–7:00 | Disruption | The storm blows Shisu into the river. She survives on a water-hyacinth raft but her wings are soaked; she cannot fly. |
| 7:00–8:00 | Dark turn | The storm ends, the mother is missing, the chicks cry from hunger, and predators hear them. Thuku promises to feed and guard them, then realizes he has no idea what chicks eat. |
| 8:00–9:30 | Parallel journey | Fireflies guide the stranded mother to fisherman Binu's boat. He shelters her for the night while she worries about her chicks. |
| 9:30–11:15 | First trial | Fox Kheku imitates the mother's call at night. Thuku notices the voice is cracked and coming from the ground, not from a flying bird, and tricks him away. Tinku and Thuku hunt soft insects; Chhoton lets his brothers eat first. |
| 11:15–13:40 | Second trial | A cormorant aunt teaches Shisu to dry her wings in the sun. She flies again but cannot recognize her home from the sky: every tree looks alike. |
| 13:40–15:30 | Second trial | Kaloo lures Thuku away with a fake cry for help and attacks the nest. The small doorway blocks the crow's head; Tinku fights him off; Thuku returns and understands his own foreshadowing. |
| 15:30–18:05 | Clever turn | Tinku suggests a sound that carries farther than sight. Thuku drums on a hollow dead palm trunk: “thok thok thok.” The sound rolls across the water and Shisu recognizes it, following it upstream. |
| 18:05–20:55 | Climax | Crow, fox, and kite attack together while Thuku is at the river. The chicks drum from inside the nest; Tinku rallies village birds; a white “ghost” ruse routs the predators. |
| 20:55–22:45 | Reunion | Shisu reaches the mango tree and embraces her chicks. Thuku's small door, drum sound, and neighbours all pay off. |
| 22:45–24:05 | New equilibrium | Days later the chicks learn to fly. Shisu thanks Thuku; he answers that neighbours help neighbours. |
| 24:05–24:40 | Moral and CTA | The village's favourite tune is Shisu's whistle plus Thuku's tap. Narration states the moral: selfless help returns as love; subscribe CTA. |

### What makes it work

- **A clean emotional contract in 14 seconds.** Three vulnerable chicks plus unseen predators tells the viewer exactly what to fear and what to hope for before the title appears.
- **A physical object carries the theme.** The nest doorway is introduced as comedy, then saves the chicks in Act 3. The drum is introduced as a hollow tree, then becomes the rescue signal. The story is engineered from plants and payoffs.
- **Parallel cross-cutting.** The mother's river journey and the home-front siege alternate, so both threads keep generating suspense without a villain exposition scene.
- **A ladder, not a single fight.** Fox trick → crow solo attack → three-predator finale. Each escalation uses a different trick and a different counter-trick.
- **A comic chorus and a brave small ally.** Tinku's bravado and the chicks' personalities give the dark middle act warmth and rhythm.
- **A song as the final button.** The “thok thok + whistle” motif becomes a diegetic tune, then a moral, then a CTA.

### Craft ceilings observed

- Character animation is mostly limited rig work; emotional peaks rely on camera moves and music more than on body acting.
- Many backgrounds and poses recur; the storm chapter is visually distinct, but later scenes share the same green-grove palette.
- Audio is loud and flat: integrated loudness −16.4 LUFS, loudness range 3.7 LU, true peak −0.2 dBTP, 1-second RMS mean −19.7 dBFS with only 0.4 dB standard deviation. There is no silence ≥0.8 s at −38 dB.
- No chapters, no caption track, and the subscribe CTA arrives only in the final seconds.

## 4. Reference 2 — “রাত বারোটার অদৃশ্য যাত্রী” (The Invisible Passenger at Midnight)

| Field | Value |
|---|---|
| Video ID | `pnkgtgEilWY` |
| Published | 18 December 2026 |
| Runtime | 15:54 (954 s) |
| Views / likes at snapshot | 70,317 / 240 |
| Video | 1280×720, 30 fps, H.264, ~549 kbps |
| Audio | AAC stereo, 44.1 kHz, 128 kbps |
| Lane | Rural folk horror |
| Promise | A van driver breaks a village rule on a flooded bridge and discovers his invisible passenger has been trying to get home for 28 years. |

### Story spine (paraphrased)

| Time | Beat | What happens |
|---|---|---|
| 0:00–0:14 | Cold open | Midnight, moonlit wooden bridge, an empty van suddenly feels heavy; a mirror shows a white-saried figure; a voice warns “don't look back.” |
| 0:14–0:24 | Title card | “শেষ ভ্যান” over the moonlit bridge. |
| 0:24–2:00 | Rule and world | Kajoldighi village has one road and one old wooden bridge. Children fish there by day; nobody stays after dusk. Van driver Moti hears the rule: crossing with an empty van, never look back. Nobody knows who made the rule. |
| 2:00–2:43 | Breach | Mid-bridge, Moti's pedals stop. A cold breath touches his neck; he smells betel leaf and wet earth. The rear seat is wet and a betel quid sits on it. |
| 2:43–3:27 | Clue and fear | Moti's pregnant wife needs money and care. His father Idris sees the betel quid, panics, and tells him to leave it at the bridge. |
| 3:27–5:00 | Father's wound | Idris was once the region's best van driver but quit after one night 28 years ago, on Moti's birth night. He mutters that the passenger asked how far the house was. He has had fever since; Moti has not slept. |
| 5:00–5:49 | Dream omen | The mother's voice says she is coming, not to call her, and that on the night she is called someone will bring her. Moti wakes at the door. |
| 5:49–6:39 | Mirror reveal | The rule forbids looking back, not looking in the mirror. Moti sees the old woman in white and asks who she is. She says there is no time; his wife is suffering; take her to Idris's house. |
| 6:39–7:52 | Identity | The passenger is Amiron, Moti's mother, a midwife who died 28 years ago on the night he was born. Idris was the van driver who looked back; the van overturned and the current took her. He lied that she ran away and invented the rule so that one day someone would unknowingly carry her home. |
| 7:52–9:20 | Race and confession | Storm floods the roads; the pregnant wife is in labour; phones are dead; the midwife cannot cross. Moti begs the ghost to save his wife. She tells him to drive and not look back: if she turns, the 28-year search resets. |
| 9:20–11:00 | Arrival | At Idris's house, two women are inside. The ghost enters, delivers the baby, and is gone. |
| 11:00–12:55 | Dawn | A nurse says mother and daughter are both well, and asks about the old woman who was sitting beside them. Idris confesses the 28-year lie: the rule was never to protect people from the ghost, but to bring the ghost home. |
| 12:55–14:50 | Resolution | The baby is named Amiron. Fear leaves the bridge once the truth is told. |
| 14:50–15:40 | Poignant echo | Final narration reframes the rule: if the van feels heavy on a night road, don't look back; maybe someone only wants to go home. |
| 15:40–15:54 | End card and CTA | “সমাপ্ত” over the bridge, subscribe card, closing line. |

### What makes it work

- **The hook is a rule plus a violation.** The viewer learns the rule in the first 14 seconds and immediately wants to see it broken.
- **The ghost is sympathetic.** Amiron is not a monster; she is a midwife trying to keep a 28-year-old promise. The horror engine converts cleanly into tearjerker emotion.
- **Fair-play clue design.** Betel quid, wet seat, cold breath, the mirror loophole, the father's panic, the missing mother, the storm, and the midwife's bag all plant information that pays off later.
- **A strong point-of-view flip.** “Does a ghost ever ask for a house address?” reframes the haunting: the ghost is not hunting Moti; she is asking for directions.
- **Spatial clarity.** One road, one bridge, one house, one river. The audience always knows where everyone is, so the storm and the climax feel tense rather than confusing.
- **A final line worth repeating.** The closing reframe turns a horror rule into a compassionate thought and invites comments without begging.

### Craft ceilings observed

- Limited lip-sync and body animation; scares rely on staging, lighting, and sound more than motion.
- The middle act's dialogue exchange is visually static in places, carried by narration.
- Audio is similarly flat and loud: −16.3 LUFS, LRA 3.1 LU, true peak +0.1 dBTP, 1-second RMS mean −18.8 dBFS with 0.2 dB standard deviation, no silence ≥0.8 s at −38 dB.
- The ghost's “scary” imagery is stronger than its emotional close-ups; the reunion could land harder with more expressive character animation.

## 5. The Shared Signature Formula

| Element | Fable reference | Horror reference | Design rule |
|---|---|---|---|
| Cold open before title | 14 s | 14 s | Start in trouble; no logo bumper |
| Title card in-point | 14.0 s | 14.0 s | Cut title at 12–15 s |
| Title hold | ~5 s | ~10 s | 5–8 s with living background |
| Runtime | 24:41 | 15:54 | Fable 20–26 min; horror 15–22 min |
| Distinct visual changes | 230 (9.3/min) | 137 (8.6/min) | 8–10/min overall; 10–12 in minute one |
| Median shot length | 4.5 s | 4.5 s | 4–5 s |
| Mean shot length | 6.4 s | 6.9 s | 6–7 s; allow longer establishing and finale holds |
| Longest hold | 43 s | 33 s | Only for title, song, or finale; animate inside the hold |
| Active motion at 4 fps | 83.8% active + 4.3% subtle | 84.1% active + 8.8% subtle | Near-static frames under 1% |
| Narration density | ~79 words/min | ~51 words/min | Fable 75–85; horror 50–65 |
| Integrated loudness | −16.4 LUFS | −16.3 LUFS | Target −14 LUFS (YouTube reference level) |
| Loudness range | 3.7 LU | 3.1 LU | Target 5–7 LU for more life |
| True peak | −0.2 dBTP | +0.1 dBTP | Target ≤ −1.0 dBTP |
| Dead air ≥0.8 s at −38 dB | None | None | None; keep a continuous bed |
| Mean luma (0–255) | 177.9 | 127.1 | Fable bright; horror dark |
| Mean saturation | 46.6% | 52.2% | Both saturated; horror is more saturated but darker |
| Dominant palette | Greens, sky blue, storm indigo | Navy, river blue, cream moonlight, amber lantern | 60-30-10 palette discipline |

## 6. What to Keep, What to Improve

### Keep (proven DNA)

1. **Cold open at 14 seconds, title at 14 seconds.** Both references do this. It delays the title long enough to earn attention and gets the brand in before the first scroll impulse.
2. **A story engine that can be said in one sentence.** Mother separated from chicks; ghost passenger looking for a house. Simple engine, rich complications.
3. **Wall-to-wall sound.** No dead air. Narration, dialogue, ambience, foley, and score form one continuous bed.
4. **A rhythmic cut pattern.** Roughly one visual change every 4–7 seconds, with faster cutting in the first minute and during climaxes, and longer holds for title, awe, and emotional landing.
5. **Two clearly differentiated visual lanes.** Bright, green, family-friendly fable; dark, blue, lantern-lit folk horror. A viewer can tell which lane a thumbnail belongs to in half a second.
6. **A fair-play emotional payoff.** Clever physical payoffs in the fable; a sympathetic ghost and a reframed rule in the horror.
7. **Poster-grade packaging.** Two-line Bengali title, a clear hero, a clear threat, high contrast, and a single dominant emotion.

### Improve (the Stellar upgrade)

1. **Character acting:** add real anticipation, overshoot, weight, gestures on stressed syllables, eye darts, blinks, and breathing. Do not rely on mouth flaps and camera drift alone.
2. **Hero shots:** build 3–5 “stun” shots per film — a mirror reveal, a storm transformation, a flood rescue, a flight montage, a ghost-lit river — where full animation and lighting craft concentrate.
3. **Asset variety:** build 3–4 variants of recurring backgrounds (time of day, weather, damage) and 3–4 pose sets per lead so scenes do not feel like the same card reused.
4. **Dynamic mix:** keep the wall-to-wall bed but restore dynamics. Target −14 LUFS integrated, 5–7 LU range, −1.0 dBTP, clear dialogue, and deliberate quiet moments inside the music rather than dead air.
5. **Voice cast:** one narrator plus distinct character voices; avoid a single flat TTS voice reading every line. Give the ghost a soft, close, breathy voice, not a monster growl.
6. **Captions and chapters:** ship a clean Bengali SRT and meaningful chapters. The references leave this retention and accessibility value on the table.
7. **End screen:** the reference end card is a subscribe card over a still. Upgrade to a 15–20 s living end screen with “সমাপ্ত”, a subscribe prompt, and a next-story teaser that matches the viewer's mood.
8. **Brand coherence:** align channel art, playlists, titles, and end screens with the actual content lanes.

## 7. Ethical Boundary

The references are research inputs. Their scripts, character names, scenes, art, thumbnails, logos, music, and voices belong to their creators. This skill copies none of them. Every example in this repository is an original story with original characters. When prompting generative tools, describe visual properties (flat vector storybook, layered 2.5D, rural Bengal palette) rather than naming the channel, its characters, or any studio or living artist.
