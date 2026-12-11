---
description: Pick a course to focus on, then load its current state and next step
argument-hint: [course name or folder]
---

Select a course to work on in this learning hub.

Input from the user: $ARGUMENTS

Steps:

1. **List the courses.** Read `course.md` and the folders under `courses/` (ignore `_template`). Note each course's status (Active / Paused / Completed).
2. **Pick the course.**
   - If the input names a course, match it to a folder (case-insensitive, partial match OK). If several match, ask which one.
   - If there is no input, ask the user to choose. Show Active courses first, then Paused, then Completed, each with its progress and next step from `course.md`.
   - If there are no courses yet, say so and suggest `/new-course <name>`.
3. **Set it as the current focus.** In `course.md`, update the line `**Current focus:** ...` to `**Current focus:** [<Course Name>](courses/<slug>/)`.
   If the course was **Paused**, ask whether to resume it. If yes, move its row from Paused to Active and set its status to Active in its `README.md`.
4. **Load the context.** Read the course's `README.md`, `plan.md`, `current-state.md` and the latest 3 entries of `log.md`.
5. **Brief the user** in a few lines:
   - Course name and overall progress
   - Where they left off (module / lesson)
   - Next step
   - Any open blockers or questions
   - Which plan milestones are still unchecked
6. For the rest of the session, treat this as the active course. When the user studies, finishes a lesson or asks to save progress, update this course's `current-state.md`, add a dated entry at the top of its `log.md`, tick finished milestones in `plan.md`, and keep its row in `course.md` (progress, next step) in sync.
