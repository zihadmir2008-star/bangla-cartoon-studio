# Workflow · Moral Animal Fable

Use this recipe for a 20–26 minute Bengali animal fable with a warm storybook look, a mother-child or friendship bond, an escalating threat ladder, clever physical payoffs, and a closing song or moral. Default runtime: 22 minutes; default cut rhythm: 8–10 cuts/min; default narration density: 75–85 Bengali words/min.

## 0. Inputs

- Original premise and emotional promise.
- Target runtime (20, 22, or 26 minutes).
- Language: Bengali (standard, natural, light rural flavour).
- Tool tier: indie, studio, or agentic.
- Audience: family / all ages; no graphic peril.

## 1. Build the Story Bible

Complete `templates/story-bible.yaml` with these fields:

| Field | Guidance |
|---|---|
| Title | Working Bengali title + English transliteration; 2–5 words |
| Logline | 25 words max; protagonist + goal + obstacle + emotional cost |
| Bond | Who loves/protects whom; what threatens the bond |
| Hero | Small, kind, underestimated; has a practical skill and a flaw |
| Partner | The emotional anchor (mother, sibling, friend, elder) |
| Escalation ladder | Three trials: single trickster → direct predator/system → combined threat while protector is absent |
| Clever turn | A plan that uses three earlier plants: an object, a skill, a relationship |
| Moral | One or two sentences, spoken once after the emotional landing |
| Song | Optional 20–45 s closing song using a sound motif from the story |
| Colour script | Morning home → disruption/storm → separation/night → dawn/climax → golden finale |

### Beat template for 22 minutes

| Beat | Time | Target content |
|---|---|---|
| Cold open | 0:00–0:14 | Trouble around the bond; no title; one sound motif |
| Title card | 0:14–0:20 | Title over living art; 5–6 s hold |
| Ordinary world | 0:20–3:00 | Introduce hero, skill, flaw, home, bond, and a seed of foreshadow |
| Inciting incident | 3:00–4:30 | A choice that costs the hero; the bond is threatened |
| Escalation 1 | 4:30–8:00 | First trial: trickster/observation; hero learns threat is smart |
| Disruption / separation | 8:00–10:00 | Storm, flood, capture, or loss; parallel journeys begin |
| Escalation 2 | 10:00–14:00 | Second trial: direct force; a planted feature saves them; hero learns weakness is strength |
| Dark night | 14:00–15:45 | Lowest point; protector absent; all seems lost; quiet character beat |
| Clever turn | 15:45–19:30 | Planted clues combine; community/skill/object pay off; hero acts |
| Climax | 19:30–21:15 | Third trial: combined threat; theatrical bluff/clever plan; emotional peak |
| Reunion / new equilibrium | 21:15–22:30 | Embrace, thanks, changed relationship, visual echo of opening |
| Moral / song / CTA | 22:30–24:00 | Closing song or moral, title motif, natural CTA |

For 18 minutes, compress ordinary world and escalation 1 by ~20%; for 26 minutes, expand the journey and community, not the exposition.

## 2. Write the Script

- Budget 1,500–1,870 Bengali words for 20–22 minutes, plus song lyrics. Count words after the read-aloud pass.
- Alternate narration and dialogue. Let the narrator carry time, place, and interior thought; let characters carry conflict, jokes, and emotion.
- Write **sound-first**: tap, whistle, drum, splash, wind, door creak. Plant each sound at least twice before its payoff.
- Give each lead a distinct verbal habit and sentence length.
- Mark the script in this format so `script_to_voice_cues.py` can parse it:

```markdown
## SCENE 03 — THE SMALL DOOR
[NARRATOR] (warm, amused) Three days of work, and the woodpecker had built a door just one beak wide.
[HERO] (proud) Big enough for a mother. Too small for a crow.
[VILLAIN] (smooth, off-screen) Patience. Every small door opens eventually.
[SFX] distant thunder roll; leaves rustle; woodpecker taps twice.
```

- Keep dialogue lines under ~25 Bengali words so they fit a 2–5 s shot and a clean mouth chart.
- End every 2–3 minutes on a question or a turn.
- Read the full script aloud with a timer. If it is more than 10% off target, cut or expand before design.

## 3. Design Pass

1. **Style frame:** one image per act (ordinary world, disruption, night/separation, climax, finale).
2. **Character sheets:** hero, partner, 2–3 allies/comic relief, 2–3 antagonists. Complete `templates/character-bible.yaml` for each.
3. **Palette:** lock fable palette from `references/03-visual-bible.md`; map each character to one signature accent.
4. **Environment kit:** minimum 8 locations from the Bengali environment kit, with day/night/storm variants for the main ones.
5. **Prop kit:** draw every plant/payoff object: doorway, drum, lantern, needle, thread, pot, letter, etc.
6. **Hero shots:** choose 3–5 and write them into the shot list before boards.

## 4. Animatic Pass

- Create `templates/shot-list.csv` with 150–230 shots for 22 minutes (about 9 cuts/min).
- First minute: 10–12 cuts, hook in 14 s, title at 14 s.
- Dialogue scenes: cut on reactions; use inserts for clues.
- Check motion in every shot: camera move + character action + ambient life.
- Add temp music and key SFX. Record/TTS scratch narration.
- Lock the animatic. No story changes after this point without a change-control decision.

## 5. Asset and Audio Pass

- Build layered backgrounds (5+ layers, 108–115% overscan).
- Build rigs with named parts, mouth sets, eye rigs, prop attach.
- Record/TTS voices with distinct casting; check pronunciation glossary.
- Build music: hero/home theme, threat ostinato, comic motif, final song.
- Build ambience/foley library for each location; include the sound motif (tap, whistle, drum).
- Log licenses and AI tools in `manifest.csv`.

## 6. Animation and Edit Pass

- Animate in this priority: story clarity → emotional close-ups → hero shots → secondary motion → polish.
- Keep 3 motion levels alive in every shot; no static holds over 2 s.
- Use the cut rhythm targets; speed up during the climax, slow down for reunion and moral.
- Build the five-layer mix; target −14 LUFS, −1.0 dBTP, LRA 5–7 LU, no dead air.
- Add watermark, title card, end card, and CTA.

## 7. Packaging Pass

- Title: hero + surprising problem + emotional question + lane tag.
- Thumbnail: bright poster, hero + threat, two-line Bengali hook, one clear emotion.
- Description: hook, stakes, character list, moral, subscribe CTA, credits, hashtags.
- Chapters, SRT, 3 Shorts, end screen with a same-lane suggestion.
- Run the packaging gate in `references/08-youtube-packaging.md`.

## 8. Fable-Specific Checks

- [ ] The bond is established before it is threatened.
- [ ] The hero's smallness/flaw becomes the reason for the final win.
- [ ] Each escalation uses a different tactic and a different counter-tactic.
- [ ] The final plan uses at least three earlier plants.
- [ ] The moral is earned by action, not preached in dialogue.
- [ ] The song/moral reprises a sound motif from the story.
- [ ] Peril is tense but never graphic; no character is tortured or humiliated.
- [ ] The ending image echoes the opening image with changed meaning.

## 9. Worked Mini Example

See [`examples/fable-mini-kit/`](../examples/fable-mini-kit/) for an original 22-minute fable, “টুনটুনির ছাতা” (Tuntuni's Umbrella): story bible, 12-shot opening sequence, audio cue sheet, and metadata. Use it as a structural model, not a script to copy.
