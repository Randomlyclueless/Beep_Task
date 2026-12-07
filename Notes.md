# Job Feed - Notes
## Live Application

[Click here to view Job Feed](https://beep-task-4d9g.onrender.com)


## Application Diagram

![Job Feed Architecture](./diagram.png)

## AI Usage and Prompt Reference

- **Repository context:** Generated using Gitingest.
-**Gitingest file:** [View Gitingest output](./randomlyclueless-beep_task-8a5edab282632443.txt)
- **Purpose:** The Gitingest file was used to provide the AI with the project's repository structure and source-code context while preparing prompts and implementing the assigned features.

  
- **Architecture diagram:** ![Application Architecture](./diagram.png)


## Prompts Used
**1.** - consider the given files and explain me all aspects of this repository , what does the code do , how does it function, what does the json dataset file have and also read the issue.md file and tell me what are issues concerned witht the repo and based on the analysis of code and the goal we want to achieve , i have attached the output of test cases and where they have failed , Tell me where is code broken and how we can fix it

**2.** - next give implementation for search functionality , api and also include steps for FAST API integration and also include the sorting functionality,frontend code, also give integration of frontend and backend

**3.** - Do pagination of keeping only 10 records on one page and for the frontend i want the UI to be combination of creme and Olive green , use heading/title of Jobfeed

## Issues Faced and Fixed

1. Python is case-sensitive, so city names with different capitalization were not matching. Fixed this by converting city names to lowercase.

2. The code used `nums[-1]`, which picked the last number instead of the minimum experience. Fixed this by selecting the smallest number.

3. Duplicate jobs were not identified when company names, job titles or cities had different capitalization. Fixed this by converting them to lowercase before comparing.

## Changes Made

- Added search functionality for city and job role.
- Added a fresher-only filter.
- Created a FastAPI endpoint to connect the frontend and backend.
- Added sorting to show the newest jobs first.
- Connected the frontend with the Search API.
- Added pagination to display 10 jobs per page.
- Changed the frontend colours to olive green and cream.
- Named the application Job Feed.
