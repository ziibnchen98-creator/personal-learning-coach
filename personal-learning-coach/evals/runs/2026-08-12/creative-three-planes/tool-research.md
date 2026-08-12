# Tool and research trace — creative three-plane route

Research window: 2026-08-12T02:00:00Z–2026-08-12T03:00:00Z  
Policy: link and original summary only; no video, article, worksheet, image, transcript, or paid lesson was copied into the package.

## Query log

| Channel | Saved query | Opened result |
|---|---|---|
| Open web | `portrait drawing planes light shadow beginner practice Proko` | https://www.proko.com/course-lesson/shading-light-and-form-basics ; https://rapidfireart.com/2016/07/19/how-to-shade-the-ultimate-tutorial/ |
| Official course | `site:proko.com course shading light form lessons assignments` | https://www.proko.com/course-lesson/shading-light-and-form-basics ; https://www.proko.com/course/the-shading-course |
| Community | `site:reddit.com/r/learnart rendering shading course recommendations planes 3 values` | https://www.reddit.com/r/learnart/comments/18wipxm/renderingshading_course_recommendations/ |
| YouTube | `Proko Shading Light and Form Basics YouTube V3WmrWUEIJo` | https://www.youtube.com/watch?v=V3WmrWUEIJo |
| Practice | `drawing planes practice worksheet light shadow portrait` | RapidFireArt practice section and Proko egg assignment |
| GitHub | Not applicable | This run selects art instruction; it does not implement software or reuse code. The reason is saved rather than silently skipping the channel. |

Machine-readable copies of every run, time, status, and result URL are in `learning-project.json#research_runs` and `artifacts/research-runs.json`.

## Content inspection

### Selected backbone — Proko, Shading Light and Form – Basics

URL: https://www.proko.com/course-lesson/shading-light-and-form-basics

What was actually opened and checked:

- The page identifies Stan Prokopenko and places the lesson in Figure Drawing Fundamentals.
- The visible lesson body says light and shadow are two main zones; the terminator occurs where planes start turning away from light.
- The body distinguishes form shadow from cast shadow and describes reflected light, core shadow, halftone, center light, and highlight.
- The visible assignment asks the learner to shade an egg under one direct light, keep lights and darks separate, identify shadow shapes, then change the light angle and draw again.
- The page exposes a transcript download entry; the plan links the page but does not copy that transcript.
- The official YouTube result is `V3WmrWUEIJo`, approximately 07:16. Exact subtitle availability was not independently confirmed, so the project records subtitle status as `unknown` and treats the transcript-bearing Proko lesson page as the primary path.

Fit decision: selected as `backbone`. Only the two-zone, terminator, plane-angle mechanism and changed-light exercise enter the schedule. The learner is not assigned detailed halftone/reflected-light rendering.

### Selected supplement and fallback — RapidFireArt

URL: https://rapidfireart.com/2016/07/19/how-to-shade-the-ultimate-tutorial/

What was actually opened and checked:

- `Intro to Planes` explains that flat surfaces are planes and that planes facing light receive more light while planes turning away receive less.
- The portrait-specific paragraph recommends simplifying face areas into planes before shading.
- `Representing Form` asks the learner to analyze contours and decide how to shade before drawing.
- `Shading Practice` exposes simple-object setups, printable worksheets, pressure/value drills, and contour analysis. The route selects only the plane and contour parts plus binary classification; it does not redistribute worksheets.

Fit decision: selected as `supplement` and used as the fallback path if the Proko video is inaccessible.

### Community discovery signal — r/learnart

URL: https://www.reddit.com/r/learnart/comments/18wipxm/renderingshading_course_recommendations/

The discussion includes a recommendation to learn structure/planes and start with two or three values before expanding to a larger value scale. This was useful only as a discovery/sequencing hypothesis. It was not treated as factual authority and was independently checked against the Proko lesson body and RapidFireArt practice material.

### Rejected course — Proko, The Shading Course

URL: https://www.proko.com/course/the-shading-course

The opened course page described an in-depth ten-week course, listed 68 lessons/41 free lessons, modules from separating light and shadow through organizing values and inventing shading, and a $250 price at check time.

Rejection decision: the course is too broad, long, and expensive for a six-hour plane-analysis target; its full value-development arc also conflicts with the user's explicit boundary. The candidate remains recorded rather than disappearing from the evidence chain.

## Selection and coverage result

- `node-three-major-planes`: Proko mechanism + RapidFireArt portrait-plane explanation and contour exercise.
- `node-light-shadow-boundary`: Proko two-zone/terminator lesson + RapidFireArt plane-angle explanation.
- `node-five-tones`: `user_skipped` after explicit dependency challenge. No material is scheduled for it.
- High-impact backbone has `res-rfa-planes` as fallback. Link drift and subtitle uncertainty are disclosed in `risk-resource-drift`.

