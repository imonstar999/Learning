# Learning Hub

This folder is a personal learning hub.

- `course.md` is the main index of all courses (Active / Paused / Completed / Wishlist).
- Each course lives in `courses/<course-name>/` (lowercase, dashes), created by copying `courses/_template/`.
- Course folder files: `README.md`, `plan.md`, `current-state.md`, `log.md`, `notes.md`, `resources.md`.
- When a course is added, moved or finished, update its row in `course.md`.
- After a study session, update `current-state.md` and add a dated entry at the top of `log.md`.
- The `**Current focus:**` line at the top of `course.md` names the course being worked on now. Treat it as the active course unless the user picks another.

## Commands
- `/new-course <name>`: create a course folder from the template, fill it in, and add it to `course.md`.
- `/select-course [name]`: set the current focus course and summarize where I left off.
