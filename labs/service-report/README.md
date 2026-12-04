# Windows service report

Read-only PowerShell inventory for Windows. Run `./Get-ServiceReport.ps1 -Name EventLog` for the event log service, or omit `-Name` for all services. Pipe the output to `ConvertFrom-Json` for processing. Each snapshot includes a UTC timestamp, a count and a list of name, display name and status records. An unknown literal service name raises an error; a wildcard matching nothing returns an empty list.

Verified on Windows, 2026-12-04: the EventLog query produced one record with status Running; requesting MissingPortfolioService008 raised a service lookup error. Service state varies by machine. Next exercise: compare two snapshots and explain a state change.
