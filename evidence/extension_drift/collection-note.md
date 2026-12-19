# Collection interruption

Two collection commands were inadvertently started concurrently. Both containers were stopped after
run-01 and run-02 had completed. Their saved traces start from empty memory and use the same frozen
case and shared scorer; the run folders are distinct. No interrupted attempt is counted as a run.
A single continuation command requests three remaining runs. Complete-run cost estimates exclude
any interrupted requests, so they are not a statement of the account's total billed cost.
