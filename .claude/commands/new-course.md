---
description: Create a new course folder from the template and add it to course.md
argument-hint: <course name> [details: source, goal, progress...]
---

Create a new course in this learning hub.

Input from the user: $ARGUMENTS

Steps:

1. **Work out the course name.** Take it from the input. If none was given, ask the user for it.
   Make a folder slug: lowercase, words joined with dashes, no special characters (e.g. "Python Basics" → `python-basics`).
2. **Check it doesn't already exist.** If `courses/<slug>/` exists, tell the user and stop. Offer `/select-course <slug>` instead.
3. **Collect details.** Use whatever the input already gives. Ask the user only for what is missing, in one short question:
   - Topic / what it covers
   - Source (platform, book, instructor, URL)
   - Goal: what they want to be able to do at the end
   - Current progress (just starting, or already partway?)
   - Target finish date and study schedule (optional)
   If they say "skip" or don't know, leave those fields as placeholders.
4. **Create the folder.** Copy every file from `courses/_template/` into `courses/<slug>/`.
5. **Fill in the files** using the details:
   - `README.md`: name, status `Active`, started = today's date, target finish, source, why.
   - `plan.md`: goal, a module/milestone checklist (if the course's syllabus is known or the user gave one, use it; otherwise propose a sensible 4–8 step outline and say it's a draft), schedule.
   - `current-state.md`: last updated = today, where they are, the next step.
   - `log.md`: first entry dated today: "Course created."
   - `resources.md`: the source and any links given.
   Replace every `<Course Name>` placeholder with the real name.
6. **Update `course.md`:**
   - Add a row to the **Active** table: `| [<Course Name>](courses/<slug>/) | Active | <today> | <progress %> | <next step> |`. Remove the `_(none yet)_` placeholder row if it is there.
   - If the course was in the **Wishlist**, remove it from there.
   - Set the `**Current focus:**` line to this course: `**Current focus:** [<Course Name>](courses/<slug>/)`.
7. **Report back** briefly: the folder created, the plan outline, and the first next step.
