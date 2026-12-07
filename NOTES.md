<<<<<<< HEAD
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
=======
1st prompt
consider the given files and explain me all aspects of this repository , what does the code do , how does it function, what does the json dataset file have and also read the issue.md file and tell me what are issues concerned witht the repo and based on the analysis of code and the goal we want to achieve , i have attached the output of test cases and where they have failed , Tell me where is code broken and how we can fix it

next give implementation for search functionality , api and also include steps for FAST API integration and also include the sorting functionality,frontend code, also give integration of frontend and backend 

Do pagination of keeping only 10 records on one page and for the frontend i want the UI to be combination of creme and Olive green , use heading/title of  Jobfeed 

Why test Cases failed
1.Python being case sensitive in the function normalize_city we checked,
2.Python uses negative indexing 

3.error in dedupe
>>>>>>> a5f96ba (final touches)
