# CS 333 Final Project
Ava Chong 12/8/2026

Project is based around a basic expense tracker created in python. Code coverage is >= 75% and more than 5 integration tests are used to match the requirements listed in the rubric.

## Tests should run automatically, and then deploy if tests pass.

Per the github actions workflow set up by my .yaml file, tests will run automatically then automatically deploy the program once test pass. Every push and pull request runs the tests. A passing push to `main` will build a Windows executable and upload it as a GitHub Actions artifact named `ExpenseTracker-windows`. You can open the repository's **Actions** tab, select the latest successful workflow run, and download the artifact, and you can then xtract the ZIP and run `ExpenseTracker.exe`. 
