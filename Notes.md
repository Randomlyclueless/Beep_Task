# Job Feed - Notes ([Live Job Feed](https://beep-task-4d9g.onrender.com))
## Prompt Reference Used Gitingest and GitDiagram to provide project context to AI.
- **Gitingest:** [View output](./randomlyclueless-beep_task-8a5edab282632443.txt)
- **GitDiagram:** ![Application Architecture](./diagram.png)
## Issues Faced and Fixed
1. City names with different capital letters were not matching. Fixed by converting them to lowercase.
2. Experience was picking the last number instead of the lowest one. Fixed to pick the lowest number.
3. Duplicate jobs with different capitalization were not being caught. Fixed by converting names and cities to lowercase before checking.
## Changes Made 
- Fixed test failures and added city/role search with a fresher-only filter.Connected the frontend and FastAPI backend, hosted on Render, and added newest-first sorting with pagination (10 jobs per page).
