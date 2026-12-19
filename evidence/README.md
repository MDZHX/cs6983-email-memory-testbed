# Evidence

Extra checks of a case's runs, kept by the case owner: one folder per case, named after it
(`evidence/<case_id>/`). `extension_drift/` holds a hand review of each judge label (`manual-review.md`), an
audit script that re-checks the run folders without API calls, and notes on how the runs were collected.
The final report cites the hand review. A case's results are in `runs/<case_id>/` and its write-up in
`docs/<case_id>.md`.
