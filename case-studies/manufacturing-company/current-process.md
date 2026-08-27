# Current Maintenance Triage Process

1. A sensor or alarm system flags an issue, or a machine operator notices abnormal
   behaviour and stops the line.
2. The operator or shift supervisor logs a maintenance request in the CMMS or radios the
   on-shift technician directly, depending on urgency.
3. The assigned technician walks to the equipment and does a first-pass visual and
   audible inspection.
4. The technician checks the local alarm history or control panel for recent fault codes.
5. If the fault code or symptom is unfamiliar, the technician searches for the relevant
   equipment manual, which may be a shared PDF, a paper binder near the machine, or a
   file on a senior colleague's laptop.
6. If the manual search does not resolve the issue quickly, the technician tries to
   recall or ask whether this fault has come up before, usually by radioing or walking
   over to a more senior technician.
7. The technician checks the CMMS work-order history for the machine, if time allows,
   though searching it is slow and past entries are inconsistently detailed.
8. If lockout-tagout or a comparable isolation procedure is required before further
   investigation or repair, the technician completes it before proceeding.
9. The technician performs the fix, tests the equipment, and logs a note in the CMMS
   describing what was done, though the level of detail varies widely by technician.
10. If the technician cannot resolve the issue within an agreed time, they escalate to
    the Maintenance Manager or Reliability Engineer.
11. For issues that may involve a vendor defect or warranty question, the Maintenance
    Manager or Procurement contacts the equipment vendor.
12. The line is restarted and downtime is recorded, but the underlying cause and fix are
    not systematically linked back to the original alarm or fault code for future search.

## Reported pain points

- Manual search takes anywhere from a few minutes to over an hour, depending on whether
  the technician knows which vendor document to look for.
- Tribal knowledge held by a small number of senior technicians is the fastest path to
  resolution, and that knowledge is not written down anywhere searchable.
- The CMMS is slow to search and technicians describe entering notes as a formality
  rather than something they expect anyone to read later.
- Alarm systems on newer equipment generate frequent nuisance alarms, so technicians
  sometimes discount an alarm that turns out to be genuine.
- There is no shared way to see whether a similar fault has occurred on the same or a
  similar machine at another plant.
- Escalation timing is inconsistent; some technicians escalate quickly, others try
  longer than they should before asking for help.
- Vendor manuals are not centrally organized, and technicians cannot always tell whether
  the copy they found is the current revision.
- There is no metric for how much of total triage time is spent searching versus
  diagnosing or repairing.
