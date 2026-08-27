# Kestrel Industrial Group

Kestrel is a fictional mid-size industrial manufacturer with about 600 employees across
three plants, running CNC machining, metal stamping and final assembly lines on a
continuous two-shift schedule. Operations leadership wants to use AI to help maintenance
technicians triage equipment issues faster by combining technician notes, sensor and
alarm data and equipment manuals, in order to reduce unplanned downtime. The initial
request came from the VP of Operations, who describes the goal as "get the right fix
information in front of a technician before the line has been down for an hour."

## Business context

- Unplanned downtime on the highest-throughput lines costs several thousand dollars per
  hour in lost production and expedited-shipping penalties to customers.
- The most experienced maintenance technicians, who carry most of the informal
  troubleshooting knowledge, are approaching retirement, and technician turnover on
  night shift has been rising for two years.
- Equipment comes from more than a dozen vendors, each with its own manual format,
  revision history and support process; some manuals exist only as scanned PDFs held by
  a single technician's laptop.
- Day-to-day triage relies heavily on tribal knowledge: technicians ask a senior
  colleague or dig through paper binders rather than search a shared system.
- The plants run a mix of legacy equipment with limited sensor coverage and newer
  equipment that produces a high volume of alarms, many of which are known nuisance
  alarms that technicians already discount.
- Several machines are safety-critical and require lockout-tagout or comparable
  isolation procedures before any physical intervention.
- A computerized maintenance management system (CMMS) exists and logs work orders, but
  technicians describe it as slow to search and inconsistently filled in.
- It is not clearly defined which triage decisions a technician may act on using written
  guidance alone and which require sign-off from a more senior technician or engineer.
- Plant-floor network connectivity is inconsistent, particularly at the oldest of the
  three plants, and the sensor/alarm systems sit on a separate operational technology
  (OT) network from the office IT network.

## Learning objective

Learners must determine whether and how AI can safely support maintenance triage without
displacing the judgement and physical verification the task currently depends on, what
evidence would show the approach reduces downtime without increasing safety risk, and
what governance, access and escalation model Kestrel would need before any deployment.
