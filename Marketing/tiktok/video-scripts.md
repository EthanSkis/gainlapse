# Gainlapse TikTok video scripts (rendered, faceless)

Written Dec 5, 2026. Built from @gainlapse's own numbers (last 30 days) and Volume's library of what's beating accounts' usual reach in Fitness.

## What the data says before you script anything

- **Fat-loss timelines with real numbers win.** Top posts: "lose 10 lb" (12.6k), "muscle per month" (5.6k), "lose in a month" (4.5k). Everything else lands 1.5k to 3k.
- **Views are sliding.** Dec 3 to 5 did 460 to 1,070 a day vs 4k to 15k the week before. Same template 3x a day is probably getting stale. Video is the variety, not a replacement.
- **Formats worth stealing:** persistent on-screen tracker (6.4x usual in Fitness), counter that ticks to a reveal, same-angle before/after (huge, but needs real photos, see the warning at the bottom), and the "Wrapped" hijack (40x, timely in December).
- **House rules (from Volume memory):** no generic end CTA card. The app shows up once around 60 to 70% in, as part of the story. End on a useful takeaway plus one easy comment question, which is also the first line of the caption. Text stays inside y 280 to 1650, left of x 920 below y 1080.

## Production spec (applies to every script)

- 1080x1920, 30 fps, 15 to 25 s. Warm-wash look to match the slideshows.
- Something moves in frame 1. No static title card, ever.
- Big number on screen within the first second.
- Two audio versions of each: (A) AI voiceover via Volume `generate_voice` + low music bed, (B) text-only with TikTok auto sound. Run both, keep whichever wins.
- App beat uses real captures from `Marketing/app-store/captures/` (home, weight, recap, checkin). No mocked UI.
- Rendered here with HTML/canvas animation in Playwright, frames to MP4 with ffmpeg, scheduled with Volume `schedule_video_post`.

---

## 1. How long to lose 20 lb (real numbers)

**Format:** persistent tracker. **Length:** ~22 s. **Why:** the "lose 10 lb" topic is the account's best ever; this is the sequel with motion.

| Time | On screen | VO |
|---|---|---|
| 0.0 | "-0 lb" big at top, progress bar empty, "WEEK 0" under it. Bar starts filling immediately. | "Here's how long 20 pounds actually takes." |
| 2.0 | Week 1 hits: counter jumps to -4 lb. Tag pops: "mostly water" | "Week one, you drop four. Don't celebrate yet, that's mostly water." |
| 5.5 | Weeks 2 to 4 crawl: -5, -6, -6. Bar barely moves. Tag: "the stall everyone quits in" | "Weeks two through four feel like nothing. This is where most people quit." |
| 9.5 | Weeks 5 to 14 tick steadily, ~1 to 1.5 lb each. | "Then it gets boring and steady. One to one and a half a week." |
| 13.5 | App beat: Gainlapse weight screen, smoothed trend line | "The scale bounces every day, so I watch the 7-day trend and one lined-up photo a week in Gainlapse." |
| 17.0 | Counter lands: "-20 lb. WEEK 14 to 20" | "Twenty pounds: roughly 14 to 20 weeks." |
| 19.5 | Takeaway card: "0.5 to 1% of your bodyweight a week" + question | "How much are you trying to lose? Drop it below." |

**Caption:** How much are you trying to lose? At 0.5 to 1% of bodyweight a week, 20 lb takes most people roughly 14 to 20 weeks. #gymtok #weightloss #fatloss #gymprogress #gainlapse

---

## 2. Your scale is lying (watch the line)

**Format:** live chart draws itself. **Length:** ~18 s. **Why:** this is literally the app's 7-day trend feature, and the "water weight" post got 5 shares, the highest share rate on the account.

| Time | On screen | VO |
|---|---|---|
| 0.0 | Daily weigh-in dots start plotting fast, zig-zagging hard. Header: "30 days of weigh-ins" | "This person lost four pounds this month." |
| 2.5 | Dots spike up on day 9 and day 22. Red labels: "+3.2 lb??" "+2.6 lb??" | "On two of those days the scale said they gained three." |
| 6.0 | A smooth line draws through the noise, trending down. Label: "7-day average" | "Salt, carbs, water, sleep. Daily weight swings two to five pounds. The average doesn't lie." |
| 11.0 | App beat: Gainlapse weight screen with the same trend line | "That's why Gainlapse puts the 7-day trend next to your photos, not one weigh-in." |
| 14.5 | Takeaway: "Judge the week, not the day." + question | "How often do you weigh in? Daily, weekly, or never?" |

**Caption:** How often do you weigh in? Daily, weekly, or never? Your weight can swing 2 to 5 lb in a day from water alone. #gymtok #weightloss #scale #gymprogress #gainlapse

---

## 3. What a 500-calorie deficit actually gets you

**Format:** counter that ticks to a reveal. **Length:** ~18 s.

| Time | On screen | VO |
|---|---|---|
| 0.0 | "-500" pulses, a calendar grid starts filling day by day | "Eat 500 fewer calories a day. Here's what that's worth." |
| 2.5 | Day 7: "-3,500 cal = about 1 lb" | "One week, about a pound of fat." |
| 5.0 | Fast-forward through weeks, lb counter climbing: 4 at week 4, 8 at week 8 | "One month, about four. Two months, around eight." |
| 9.0 | Week 12 lands on "roughly 8 to 12 lb", with note "your body adapts, so it slows" | "Three months, roughly eight to twelve, because your body adapts and it slows down." |
| 12.0 | App beat: Gainlapse compare slider, week 1 vs week 12 | "Eight pounds is easy to miss in the mirror. Side by side, you can't miss it." |
| 15.0 | Takeaway: "Small deficit. Long enough. That's the whole trick." + question | "What's your deficit right now? Drop the number." |

**Caption:** What's your deficit right now? 500 a day is about 1 lb a week, roughly 8 to 12 lb in 3 months. #gymtok #caloriedeficit #fatloss #gymprogress #gainlapse

---

## 4. The holiday weigh-in (real numbers)

**Format:** counter split reveal. **Post:** Dec 26 morning. **Length:** ~16 s.

| Time | On screen | VO |
|---|---|---|
| 0.0 | Scale readout slams up: "+4.2 lb" with a shake | "Christmas dinner. Next morning: up four pounds." |
| 2.0 | The 4.2 splits into two bars: "fat: ~0.5 lb" (tiny) and "water + food + salt: ~3.7 lb" (huge) | "To gain a pound of fat you need about 3,500 calories over maintenance. One big dinner barely gets there." |
| 7.0 | Big bar drains over a 3-day mini calendar | "The rest is water and food weight. Gone in two to four days if you just go back to normal." |
| 10.5 | App beat: Gainlapse weight trend absorbing the spike | "On a 7-day trend, Christmas is a blip." |
| 13.0 | Takeaway: "One day can't undo three months." + question | "How much did the scale jump this morning? Be honest." |

**Caption:** How much did the scale jump this morning? Be honest. Almost all of it is water and food, not fat. #gymtok #christmas #weightloss #gymprogress #gainlapse

---

## 5. How long to lose 50 lb (real numbers)

**Format:** persistent tracker, long timeline. **Length:** ~24 s. **Why:** bigger goal, bigger audience, same proven topic.

| Time | On screen | VO |
|---|---|---|
| 0.0 | "-0 / 50 lb" tracker + month counter, already moving | "Fifty pounds. Here's the honest timeline." |
| 2.5 | Months 1 to 2 fly: -10, -17 | "The first couple months are the fastest. Ten, then seventeen." |
| 6.0 | Months 3 to 6 slow: -23, -29, -34, -38. Tag: "lighter body, smaller deficit" | "Then it slows, because a lighter body burns less. That's normal, not failure." |
| 11.0 | Months 7 to 10: -42, -45, -48, -50 | "Most people land it in about 6 to 12 months." |
| 14.5 | App beat: Gainlapse recap screen (week 1 vs now) | "At 50 pounds, the scale stops telling the story. The month-by-month photos do." |
| 18.5 | Takeaway: "Slower later is the plan working." + question | "What month are you on? Drop it." |

**Caption:** What month are you on? 50 lb takes most people roughly 6 to 12 months, faster at the start and slower later. #gymtok #weightlossjourney #fatloss #gymprogress #gainlapse

Number note: the curve assumes a 250 lb start at ~1% a week tapering. Keep the "roughly 6 to 12 months" range on screen so nobody screenshots one fake-precise number.

---

## 6. Your 2026 gym wrapped

**Format:** "Wrapped" hijack (40x usual, untapped in Fitness). **Post:** Dec 6 to 12, while real Wrapped is everywhere. **Length:** ~15 s, fast cards with beat-synced cuts.

| Time | Card |
|---|---|
| 0.0 | "Your 2026 gym wrapped" (bold color block, sliding in) |
| 1.5 | "You showed up 3x a week... for 6 weeks in January" |
| 3.5 | "Most-skipped day: leg day (shocker)" |
| 5.0 | "Times you said 'starting Monday': 31" |
| 7.0 | "Progress photos taken: 4. All in different lighting." |
| 9.0 | App beat: Gainlapse home with plates loaded. "2027: one lined-up photo a week. That's it." |
| 12.0 | "Which card was you? Number it below." |

No Spotify logo, colors or fonts. The joke is the format, not their brand.

**Caption:** Which card was you? Number it below. #gymtok #wrapped #gymhumor #gymprogress #gainlapse

---

## 7. Spot the difference (you can't, that's the point)

**Format:** frame-by-frame then same-angle reveal. **Length:** ~14 s. **Needs real photos, see warning.**

| Time | On screen | VO |
|---|---|---|
| 0.0 | Week 1 photo. Counter "WEEK 1". Flips to week 2, 3, 4... one every 0.6 s. | "Spot the difference week to week." |
| 4.0 | Keeps flipping to week 12. Text: "can't see it, right?" | "You can't. Neither can they. That's why everyone thinks it isn't working." |
| 7.5 | Hard cut: week 1 and week 12 side by side, same angle, wipe slider | "Now week one next to week twelve." |
| 10.5 | Takeaway: "You see yourself every day, so you never see the change." + question | "How many weeks in are you?" |

The app beat IS the reveal here: the slider is the Gainlapse compare screen.

---

## Two hard truths before we render

1. **Don't fake bodies.** Before/after is the strongest format in the library (14x to 119x usual), and it's tempting to generate AI "progress" photos for #7. Don't. Passing AI bodies off as real results is deceptive, breaks TikTok's rules on misleading content, and an app whose whole pitch is "honest progress" getting caught faking progress is a brand-ending comment section. Use your own real weekly photos, a real user who gives written permission, or skip #7. If you do use illustration, label it on screen.
2. **Video won't save a stale feed by itself.** If views stay at ~1k/day after the W8 batch, the bigger fix is fresh topics inside the fat-loss lane (50 lb, deficit math, holiday spikes), not just a new format for the same "science of X" title. Run videos in 1 of the 3 daily slots for two weeks and compare views per post against the slideshows before going all in.

## Suggested order

1. #2 Scale is lying (cheapest to render, on-feature)
2. #6 Wrapped (time-sensitive, Dec 6 to 12)
3. #1 Lose 20 lb
4. #3 500-calorie deficit
5. #5 Lose 50 lb
6. #4 Holiday weigh-in (Dec 26 only)
7. #7 Spot the difference (only once real photos exist)
