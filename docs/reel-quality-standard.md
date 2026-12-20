# Artelli Digital Reel release quality standard (20 December 2026)
Applies to every future Artelli Reel, not retroactive publishing. Keep the existing 5 PM IST slot, no duplicate posts, no narration, no personal recordings, existing budget and complete branded closing frame and caption.

## Before rendering
1. Fetch the seven most recent **published** Artelli Instagram Reels from Metricool, not simply the seven latest files. Retrieve their actual cover JPGs and production source/asset records. Compare a contact sheet side by side. Save dates, post IDs, hex palette, layout and asset identity to today's QC manifest. If prior colors are estimated, say so. If records are missing, fetch or visually reconstruct, do not pretend they are known.
2. Select an audience-specific hook and useful new concept. Avoid another Google/WhatsApp walkthrough immediately after the recent concentration unless analytics strongly justify it. Rotate customer stories, practical demonstrations, comparisons, tutorials, humour and myths. Verify specific tool settings and claims using authoritative sources; label mock interfaces and AI illustrative scenes. Never imply generated people are real Artelli clients.
3. Design a clearly distinct background/accent palette, typography arrangement, and cover composition. Do not simply recolour rounded information cards. Do not reuse the same lead photograph, key scenario image, or music motif as any of the preceding seven posts. Prefer fresh licensed footage or original realistic AI illustrations with distinct environments, subjects and camera angles; record source, rights and intended scene. Use original or properly licensed instrumental music only. Use graphics for actual explanation, not decoration.
4. Storyboard meaningful visual events every 3–5 seconds (or sooner), with more frequent relevant step reveals where needed. A pan, zoom, progress line, moving cursor without any meaningful action, or a recolour alone is not a new beat. Keep text stable for actual reading time and use understandable language. Show concrete actions and the before/after; avoid dense copy. The first frame should communicate an immediately understandable reason to watch. Use a dedicated 5–6 second branded closing frame showing ARTELLI DIGITAL, artellidigital.com, info@artellidigital.com and +91 7760111184; include those contacts in the caption.

## Actual-render gate
Run from repository checkout with Python 3, Pillow, FFmpeg and ffprobe. Use the rendered files, never just the source script or a cover preview. First run an audit to generate the one-second sheet:
```sh
python scripts/reel_quality_gate.py reel.mp4 cover.jpg --audit --sheet reel-sheet.jpg --output technical.json
```
Inspect the complete sheet, then inspect relevant full-size frames, especially the hook, action steps, transitions and end card. Inspect actual video motion at transitions and around instructional beats; use playback where available. The machine frame delta is only a clue, not proof of a meaningful change. Validate each explanation against the actual image and safe margins. Check every audio sample via the full decode and levels check; listen through the soundtrack if an audio playback capability exists. If it does not, explicitly record that subjective audio listening was unavailable and review source/music provenance, waveform and decoded audio evidence instead. Do not claim listening or real-time playback if not performed. Check AI-content disclosure if relevant: when the publisher offers the applicable Instagram disclosure switch use it as required, and clearly describe realistic AI-generated imagery in the caption; report any unavailable platform switch without claiming a label was applied.

Prepare a JSON manifest for those exact file hashes. Include topic, palette hex list, layout, asset_sources, music_source, caption, video_sha256, cover_sha256, closing_start_seconds, visual_beats_seconds (starting at 0 and listing genuinely distinct story beats), review_evidence (seven-post comparison, frame checks, reading times, source links, soundtrack evidence and limitations), and review object with true values only when actually confirmed: fresh_palette, distinct_layout, fresh_visual_assets, music_variety, readability, factual_accuracy, meaningful_visual_changes, cover_reviewed, closing_contacts_reviewed, audio_audited, ai_disclosure_checked. Audio_audited means full technical decode and evidence, plus listening if available and honest limitations. Include prior cover file hashes and visual decisions in review_evidence. The gate rejects identical cover hashes, missing/quiet/clipping audio, invalid media, missing review, incorrect media hashes, absent contact details, and long visual-beat gaps; aesthetic and factual judgments additionally require actual review.

```sh
python scripts/reel_quality_gate.py reel.mp4 cover.jpg \
 --manifest reel-review.json --output reel-release.json --sheet reel-sheet.jpg \
 --recent-cover prior1.jpg --recent-cover prior2.jpg --recent-cover prior3.jpg \
 --recent-cover prior4.jpg --recent-cover prior5.jpg --recent-cover prior6.jpg \
 --recent-cover prior7.jpg
```
Do not schedule unless status is PASS and all subjective checks are honestly evidenced. Fix and rerender immediately, rerun the check after any change, and save the dated manifest and report in the repo. Never call an audit-mode pass a release pass. Verify successful render workflow and the actual exact video/cover public media URLs from the repo. Schedule through Metricool only after PASS, confirm brand, media, cover, auto-publish and 5 PM IST, then verify actual publication at the existing 6 PM check. If today's post is already scheduled/published, avoid duplicates and report the review outcome. Retry incomplete production at the existing hourly checkpoints, report concrete blocker when genuinely blocked; no late publishing without permission.

## 20 December retrospective
Seven published posts checked (oldest-first, IST):
| Date | ID | Palette family (visual estimates unless known from source) | Finding |
|---|---|---|---|
| Dec 16 | 470144630 | navy, cream, orange | identical cover to next |
| Dec 16 | 470377774 | navy, cream, orange | exact duplicate |
| Dec 16 | 470476469 | forest, pale green | same seated-man image/composition as next |
| Dec 16 | 471044112 | purple, gold | recolour, repeated still |
| Dec 17 | 472784952 | brown, honey, cream | text-only |
| Dec 18 | 474244846 | slate #24304A, lime #C4F36A, pearl #F7F8FC | repeated shop scenario photo with next |
| Dec 19 | 475662345 | plum #54203F, pink #FFD7E5, ivory #FFF9F1 | same photograph and similar top-photo/bottom-copy template |
The Dec 16 pair shares Git blob SHA 5540ac28a60641222e2e43391f6c3e89e4b627e9. Dec 18 and 19 also reuse the same synthesised music motif in their source. Dec 19 actual MP4: 43 sec, 720x1280, H.264/AAC, full decode passed, all 43 one-second frames reviewed. Main image changes at 4, 10, 31 and 37 seconds; same phone photograph 10–30 sec with mock UI/step copy changing at 17 and 24 sec. The ending contains the full contacts and lasts six seconds. The explanatory story is useful, but meaningful visual timing and creative variety fail the new standard. Music was technically audited over the entire track, but subjective listening was unavailable. Technical audit alone does not mean the creative standard passed. Do not repost these historical Reels. The next production should use a genuinely new style (e.g. cream/terracotta/teal with a split-screen or close-up workflow) and new subject imagery and soundtrack.
