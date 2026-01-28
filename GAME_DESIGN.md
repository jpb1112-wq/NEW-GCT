# Fleet Management Game — Design Overview

## Core Fantasy
Run a realistic rail fleet from a first‑person office view while retaining full operational control. You can observe trains depart visually from your office window, manage mechanical reliability, and execute precise timetable operations. The game prioritizes **realism**, **clarity**, and **player agency** over arcade randomness.

## Player Perspective
- **First‑person office view** as the primary interface.
- Visual access to platforms and departure tracks.
- You can walk to specific windows or monitors to **watch trains leave**.

## Fleet & Rolling Stock
Distinct train sets with individual properties:
- **M8**
- **M3A**
- **M7A**

Each train set tracks:
- Assigned conductor.
- Mechanical health and potential faults.
- Door system status.
- Scheduled departure time.

## Conductors
Conductors are assignable to each train with attributes:
- **Strictness rating** (affects boarding enforcement and door closing timing).
- **Reliability** (affects on‑time performance and error likelihood).
- **Experience** (affects handling of mechanical issues).

## Timetables
- **Exact scheduled departure times** for all trains.
- Departures can be observed visually from the office.
- Player can inspect platform status and confirm readiness.

## Door Control & Buzz System
- Player can **manually close doors** or delegate to conductor.
- **Buzz** initiates departure **only when doors are closed**.
- Late runners do **not** surge onto the train after a buzz.
  - Late runners may still be present on the platform but do not board.
- Door status is visible and auditable.

## Mechanical Issues
- Trains can develop **realistic faults** based on wear, maintenance, and randomness.
- Issues have **clear diagnostics** with consequences (e.g., delay, reduced speed, platform change).
- Player can decide to hold departure, swap train sets, or dispatch a replacement.

## Randomness & Late Runners
- **Randomness is present but constrained** to realistic events.
- Late runners occur occasionally, but:
  - They do **not** force a departure delay after buzz.
  - Doors remain closed once finalized.

## Assignment & Operations Loop
1. Assign train sets to scheduled services.
2. Assign conductors to each train.
3. Monitor mechanical status.
4. Validate platform readiness.
5. Close doors and buzz for departure.
6. Observe departure from office window if desired.
7. Review performance and adjust staffing/maintenance.

## Realism Goals
- Timekeeping and dispatch should feel **authentic**.
- Delays should have **clear reasons** and not feel arbitrary.
- Visual confirmation of departures reinforces control and responsibility.

## What’s New vs Old Version
- Fully new game focus: **fleet management with realism**.
- First‑person office view is central.
- Buzz and door logic are **strict and deterministic**.
- Mechanical issues are **systemic**, not random chaos.
- Timetables and assignments are **transparent and controllable**.
