# 09 · Quality Gates

Quality is a gate, not a vibe. This guide defines what must be true before a film moves from one phase to the next, what automatically blocks publishing, and how to score a finished cut with the 100-point Stellar Scorecard.

Use `scripts/qa_video.py` for the measurable checks and `scripts/build_contact_sheet.py` for visual review. Automated QA cannot judge story, acting, or cultural accuracy; a human must watch the full film on a phone and on a large screen.

## 1. Gate Map

| Gate | When | Pass condition | If it fails |
|---|---|---|---|
| G0 · Concept | After intake | One-sentence engine, lane, runtime, promise, originality confirmed | Rewrite the premise; do not start a script |
| G1 · Story | Before script | Story gate checklist in `02-narrative-engine.md` passes | Fix beats, escalation, clue ledger |
| G2 · Script | Before design/animatic | Read-aloud passes; runtime estimate ±10%; every line filmable | Rewrite dialogue; cut filler; re-time |
| G3 · Design | Before asset production | Model sheets, style frames, colour script, environment kit approved | Redesign; do not generate hundreds of shots on an unapproved look |
| G4 · Animatic | Before animation | Hook ≤14 s, title 12–15 s, 8–10 cuts/min, median shot 4–5 s, story clear with sound off | Re-cut; add/remove beats; do not animate a broken animatic |
| G5 · Picture lock | Before final mix | No story changes; all shots consistent; animation QC passes | Fix shots; do not polish sound on a changing cut |
| G6 · Audio lock | Before packaging | Loudness/true peak/dead air pass; intelligibility pass | Re-mix; do not publish a clipping or muddy master |
| G7 · Packaging | Before upload | Mobile thumbnail test passes; metadata complete and honest | Re-design thumbnail/title; do not upload with a placeholder |
| G8 · Publish | Final | Stellar Scorecard ≥80 and zero hard fails | Hold and fix |

## 2. Hard Fails (Automatic Hold)

Any one of these blocks publishing, regardless of score:

1. **Copied material:** script, characters, names, artwork, thumbnail, logo, music, or voice taken from another creator without a license.
2. **Misleading promise:** thumbnail/title shows a scene, threat, or twist that is not in the film, or hides a bait-and-switch.
3. **Character drift:** a lead changes species, proportions, eye colour, costume, or signature prop across scenes without a story reason.
4. **AI morphing on screen:** a face, hand, or body visibly melts or changes shape for more than 0.5 s in a dialogue/emotional shot.
5. **Static film:** any shot holds frozen for more than 2 s without camera/ambient motion, or overall near-static frames exceed 5% of sampled frames.
6. **No hook:** title card appears before any story trouble, or the first 14 s are a logo/landscape/credits sequence.
7. **Dead air:** any silence of 1.5 s or more with no ambience/music, or an abrupt audio dropout.
8. **Audio damage:** clipping, true peak above −0.5 dBTP, or dialogue unintelligible on a phone speaker.
9. **Bengali text errors:** misspelled title, character name, or thumbnail text; garbled AI-generated Bengali script.
10. **Policy/ethics breach:** undisclosed required AI media, sexualized or graphically violent content involving minors, gore, cruelty normalized for laughs, hate speech, or real-person voice cloning without consent.
11. **Technical reject:** wrong aspect ratio, resolution below 1280×720, frame rate mismatch, missing audio channel, broken file.
12. **Missing deliverables:** no thumbnail, no description, no SRT, no QA report.

## 3. The Stellar Scorecard (100 Points)

Score each dimension from 1 to 5 using the anchors below, multiply by the dimension weight, and sum. Be harsh: a 4 is “very good”, a 5 is “would make a viewer stop and ask how this was made”.

| Dimension | Weight | 1–2 (weak) | 3 (competent) | 4 (strong) | 5 (stellar) |
|---|---:|---|---|---|---|
| **Story & emotion** | ×5 (max 25) | Confusing engine, soft stakes, unearned ending | Clear story, some plateau, twist/payoff works but predictable | Strong hook, escalating trials, fair clues, emotional payoff | Every beat tight; the ending recontextualizes the opening; viewers will retell it |
| **Art direction** | ×4 (max 20) | Clashing styles, palette drift, generic AI look | Cohesive but plain; few memorable images | Distinct lane look, strong colour script, layered sets, appealing cast | Every act has a signature image; characters feel iconic; world feels specific and alive |
| **Animation & camera** | ×4 (max 20) | Stiff, slideshow, frozen holds, morphing | Basic rig motion, some camera drift, readable action | Real acting, weight, secondary motion, purposeful parallax, clean cuts | 3–5 genuinely stunning hero shots; physical comedy/tension lands; motion feels effortless |
| **Sound & voice** | ×3 (max 15) | Monotone voice, flat mix, dead air, clipping | Clear voice, continuous bed, basic music/SFX | Distinct cast, rich ambience/foley, music transitions, clean dynamics | Sound design tells the story; ghost/narrator voices are unforgettable; mix is cinema-grade |
| **Edit & retention** | ×2 (max 10) | Slow opening, dead middle, fumbled climax | Solid rhythm, a few slow spots | 8–10 cuts/min, strong act breaks, no filler, satisfying CTA | Every cut feels musical; no attention dip; the film feels shorter than it is |
| **Packaging** | ×2 (max 10) | Cluttered thumbnail, vague title, thin metadata | Clear promise, readable thumbnail, complete basics | Strong mobile thumbnail, honest hook title, chapters, SRT, Shorts | The package itself makes you want to click and trust the channel |

### Score bands

| Score | Verdict | Action |
|---:|---|---|
| 90–100 | **Stellar** | Publish; consider promoting and extracting Shorts |
| 80–89 | **Broadcast-ready** | Publish after fixing the lowest-scoring dimension's top two notes |
| 70–79 | **Needs revision** | Do not publish; rework the two lowest dimensions and re-score |
| <70 | **Hold** | Rebuild from story/animatic; do not polish a broken film |

### Example score calculation

| Dimension | Raw (1–5) | Weight | Points |
|---|---:|---:|---:|
| Story & emotion | 4 | 5 | 20 |
| Art direction | 4 | 4 | 16 |
| Animation & camera | 4 | 4 | 16 |
| Sound & voice | 4 | 3 | 12 |
| Edit & retention | 4 | 2 | 8 |
| Packaging | 4 | 2 | 8 |
| **Total** | | | **80 / 100 — Broadcast-ready** |

## 4. Technical Specifications

| Item | Requirement |
|---|---|
| Master video | 1920×1080, 16:9, 24 or 30 fps progressive, H.264 High Profile, 8–12 Mbps (or ProRes/DNxHD intermediate) |
| Upload file | MP4 H.264 + AAC-LC 320 kbps, 48 kHz stereo; YouTube accepts up to 4K if source is true 4K |
| Audio master | 48 kHz, 24-bit WAV; −14 LUFS integrated ±0.7; true peak ≤ −1.0 dBTP; LRA 5–7 LU |
| Loudness verification | `ffmpeg -i final.mp4 -vn -af ebur128=peak=true -f null -` or `scripts/qa_video.py` |
| Captions | Bengali SRT, UTF-8, 1–2 lines, 42 chars/line max, 2–5 s per cue, no overlap |
| Thumbnail | 1280×720, JPG/PNG <2 MB, 16:9, readable at 168×94 |
| Title | ≤100 characters (YouTube limit); hook in first 40–45 characters |
| Description | First 150 characters contain hook; 3–5 paragraphs; credits; disclaimers |
| Chapters | Start at 0:00; ≥3 chapters; each ≥10 s; no spoilers |
| Watermark | Small, consistent, 35–50% opacity, never over a face or clue |
| End card | 8–15 s, “সমাপ্ত” + subscribe + suggested video, audio bed continues |
| File naming | `[slug]_[lane]_[runtime]_master_v##.mp4` |

### Automated QA thresholds in `scripts/qa_video.py`

| Check | Pass | Warn | Fail |
|---|---|---|---|
| Integrated loudness | −14.7 to −13.3 LUFS | −16.5 to −13.3 but outside pass | outside −16.5 to −12.5 |
| True peak | ≤ −1.0 dBTP | −1.0 to −0.5 dBTP | > −0.5 dBTP |
| Loudness range | 4.5–8.0 LU | 3.0–4.5 or 8.0–10.0 LU | <3.0 or >10.0 LU |
| Dead air | no gap >1.2 s | 0.8–1.2 s | >1.5 s |
| Cut rate | 7.0–12.0 /min | 6.0–7.0 or 12.0–13.0 | <6.0 or >13.0 |
| Median shot | 3.2–5.5 s | 2.8–3.2 or 5.5–7.0 | <2.8 or >7.0 |
| Hook / title | title at 12–16 s (manual/optional check) | 10–18 s | >20 s or missing |
| Resolution | ≥1920×1080 | 1280×720 | <1280×720 |
| Frame rate | 24–30 fps | 23.976–30 | outside |
| Audio channels | stereo | mono | no audio |

The script prints a report and JSON; the lane parameter adjusts cut-rate and dead-air expectations for fable vs horror.

## 5. Story and Script Checklist

- [ ] One-sentence engine implies a relationship and a cost.
- [ ] Cold open shows trouble before the title.
- [ ] Protagonist has want, need, flaw, secret, voice, silhouette, relationship geometry.
- [ ] Three escalation trials use different attackers/tactics/costs.
- [ ] Clue-payoff ledger has no orphan clues or unearned payoffs.
- [ ] Moral/twist is stated once, in two lines, after the emotion lands.
- [ ] Final image echoes the opening image with changed meaning.
- [ ] Bengali reads naturally aloud; names are distinct and consistently spelled.
- [ ] Runtime estimate is within ±10% of target.
- [ ] Story is original; no reference names, scenes, or dialogue copied.

## 6. Art and Continuity Checklist

- [ ] Model sheets approved for every speaking lead and the ghost.
- [ ] Style contract and palette locked; colour script per act.
- [ ] At least five layers per background; 108–115% overscan.
- [ ] Time-of-day/weather variants for recurring locations.
- [ ] Every prop that matters is drawn at high detail and shown before its payoff.
- [ ] Hero separates from background in grayscale.
- [ ] Bengali typography checked by a native reader; no AI-generated script.
- [ ] No generic AI gloss, plastic 3D, extra fingers, or melted eyes.
- [ ] Watermark consistent and unobtrusive.

## 7. Animation Checklist

- [ ] Three motion levels in every shot (camera, character, atmosphere/secondary).
- [ ] No static hold >2 s without camera/ambient motion.
- [ ] Blink, breath, eye-lead, anticipation, overshoot, settle present in dialogue/emotion.
- [ ] Mouth shapes hit stressed syllables; no continuous flapping.
- [ ] Contact shadows stay grounded; feet do not slide.
- [ ] 3–5 hero shots flagged and polished.
- [ ] Cut rhythm 8–10/min overall; 10–12/min in first minute; median shot 4–5 s.
- [ ] AI video inserts ≤4 s and free of morphing.
- [ ] Scene-to-scene colour/character continuity checked.

## 8. Audio Checklist

- [ ] −14.0 ±0.7 LUFS integrated; true peak ≤ −1.0 dBTP; LRA 5–7 LU.
- [ ] No dead air >1.2 s; ambience/music bed under every transition.
- [ ] Dialogue intelligible on phone speaker and in mono.
- [ ] Narrator and characters distinguishable with eyes closed.
- [ ] Ghost voice soft, human, breathy; no monster growl.
- [ ] Plant/payoff sounds (tap, bell, coin, drum, footsteps) audible.
- [ ] Music ducks under voice; no cue ends in accidental silence.
- [ ] Song lyrics captioned; audio tail fades cleanly.

## 9. Packaging Checklist

- [ ] Title hook in first 40–45 characters; no misleading claim.
- [ ] Thumbnail readable at 168×94 px; Bengali text correct; two lines max.
- [ ] Hero separates from background in grayscale; lane recognizable in 0.5 s.
- [ ] Description: hook, stakes, character list, moral/question, CTA, disclaimer, credits.
- [ ] Tags 18–25, relevant, no competitor names.
- [ ] Chapters start at 0:00, ≥3, no spoilers.
- [ ] End screen works; suggested video is same lane.
- [ ] SRT uploaded; 3 Shorts cut/scheduled.
- [ ] AI disclosure and licenses logged.

## 10. QA Report Template

Copy [`templates/qc-report.md`](../templates/qc-report.md) into `09_qa/qc-report.md` and fill it after every full watch-through.

```markdown
# QC Report — [Film Title]

- Lane: [fable / folk_horror]
- Runtime: [mm:ss]
- Master: [file path]
- Reviewer: [name]
- Date: [YYYY-MM-DD]

## Automated QA
- [ ] qa_video.py summary: [paste key metrics]
- [ ] Contact sheet reviewed: [path]

## Hard Fails
- [ ] None / [list]

## Stellar Scorecard
| Dimension | Raw 1-5 | Weight | Points | Notes |
|---|---:|---:|---:|---|
| Story & emotion | | 5 | | |
| Art direction | | 4 | | |
| Animation & camera | | 4 | | |
| Sound & voice | | 3 | | |
| Edit & retention | | 2 | | |
| Packaging | | 2 | | |
| **Total** | | | **/100** | |

Verdict: [Stellar / Broadcast-ready / Needs revision / Hold]

## Fix List (priority order)
1. [Timecode] [Issue] → [Fix] → [Owner] → [Status]
2. ...

## Sign-off
- Director: [name / date]
- Sound: [name / date]
- Packaging: [name / date]
```

## 11. Fix Priority Matrix

When time is short, fix in this order:

| Priority | Type | Example | Why first |
|---|---|---|---|
| P0 | Hard fail | Character drift, clipping, copied asset, misleading thumbnail | Blocks publish |
| P1 | Story/emotion | Weak hook, confusing twist, dead middle | No polish can fix a broken story |
| P2 | Comprehension | Muddy dialogue, missed clue, unclear geography | Viewers leave when confused |
| P3 | Retention | Static hold, slow transition, repeated shot | Cheapest retention gain |
| P4 | Polish | Minor rig jitter, small colour shift, music mix | Improves quality after P0–P3 are clean |
| P5 | Nice-to-have | Extra particle, alt thumbnail variant | Only after everything else |

## 12. Sign-off Rule

No single person should approve their own film without a second watch. If working solo, wait at least 12 hours, watch on a phone with headphones, then watch again on a large screen with the sound low. If the story still reads and the mix still holds, it is ready for the final scorecard.
