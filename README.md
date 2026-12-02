# MITRE ATT&CK Threat Modelling Tool

A browser-based tool for threat modelling a supplier's system against the MITRE ATT&CK framework (Adversarial Tactics, Techniques, and Common Knowledge, Enterprise version 20.1).

The Security Consultant uses it during a design review with the supplier to pick out the attack techniques relevant to the system. The tool then produces an Excel workbook that:

- asks the supplier to provide evidence for the **controls** (MITRE "mitigations") that defend against those techniques, one row per control, not one row per technique;
- gives the Security Operations Centre (SOC) a live list of the techniques that need **detection rules**;
- rates every selected technique's coverage automatically as the answers come in.

Live version: <https://threat-modelling.greatatcyber.uk>

---

## Contents

1. [Running the tool](#1-running-the-tool)
2. [Step-by-step: building a threat model](#2-step-by-step-building-a-threat-model)
3. [Saving and resuming work](#3-saving-and-resuming-work)
4. [The supplier workbook](#4-the-supplier-workbook)
5. [Typical engagement workflow](#5-typical-engagement-workflow)
6. [How coverage and SOC detection are worked out](#6-how-coverage-and-soc-detection-are-worked-out)
7. [Updating the MITRE ATT&CK data](#7-updating-the-mitre-attck-data)
8. [Troubleshooting](#8-troubleshooting)

---

## 1. Running the tool

- **Hosted:** open the live version above.
- **Locally:** open `index.html` in a current browser (Chrome, Edge, Firefox or Safari). There is nothing to install.

Everything runs in your browser; project details and selections are not sent anywhere. The only network request is for the ExcelJS library (`cdn.jsdelivr.net`), which writes the Excel file. Without internet access the tool still works, but only **Export JSON** is available.

---

## 2. Step-by-step: building a threat model

The tool has three steps, shown down the left-hand side. You can move between them at any time.

### Step I — Project Particulars

Record the context of the assessment:

- **Project Name** (required), **Project Description** and **Technology In Scope**: the systems, services, components and integrations being assessed.
- **Supplier**: the organisation that will complete the workbook.
- **Accountable parties**: Senior Responsible Owner (SRO), Lead Architect, Product Owner, Lead IT Support and Security Consultant.
- **Key milestones**: Pre-Production Test, Production Testing and Acceptance Into Service.

You can also **Load JSON…** to resume a saved threat model, or **Clear All** to start again (see section 3).

### Step II — Platforms in Scope

1. Tick every platform the system uses, for example Windows, Linux, IaaS (Infrastructure as a Service) or Identity Provider. The number on each card is how many techniques apply to that platform.
2. **Include Sub-Techniques:**
   - **On:** includes detailed sub-techniques, for example *Remote Services: Direct Cloud VM Connections*.
   - **Off:** parent techniques only, which gives a shorter, higher-level model.
3. **Reset techniques to match platforms** (optional) discards any manual changes on Step III and re-selects exactly the techniques that match the ticked platforms. It asks you to confirm first.

### Step III — ATT&CK Techniques

On your first visit, every technique matching the selected platforms is ticked for you. Refine the list with the supplier:

- **Click a row** to tick or untick it. Untick techniques that cannot apply to the design, such as hardware or removable-media techniques for a cloud-only service.
- **Search** by name, ATT&CK ID (for example `T1078`), tactic or platform.
- **Show selected only**, **Select all visible** and **Deselect all visible** help with bulk changes.
- **Tags** under each technique:
  - **N mitigations:** how many MITRE controls defend against it.
  - **Detection only:** MITRE lists no preventive control, so the SOC will need a detection rule.
- **The toolbar** shows how many techniques are selected and how many mitigation rows the supplier will answer.
- **View ↗** opens the technique on the MITRE ATT&CK website.

Your ticks and unticks are kept when you move between steps. They change only if you change the platforms:
- **Adding a platform** ticks the techniques that newly match it.
- **Removing a platform** unticks techniques that no longer match any platform in scope.
- **Your manual changes** on other techniques are kept.

When you're done:

- **Export JSON** saves your work (see section 3).
- **Export Supplier Workbook (Excel)** creates the workbook to send to the supplier (see section 4).

---

## 3. Saving and resuming work

- **Export JSON** saves the project details, platforms, sub-technique setting and the exact technique selection to a `.json` file.
- **Load JSON…** (Step I) restores everything, including techniques you deliberately unticked. Going to Step III afterwards does not re-select anything, unless you change the platforms.
- **Older files:** JSON files saved by earlier versions of the tool (ATT&CK version 19) still load. If MITRE has renamed a technique, it is matched by its ATT&CK ID instead.
- **Clear All** empties every field and selection.

Keep the JSON file with the project records. It is the easiest way to re-issue an updated workbook later.

---

## 4. The supplier workbook

The Excel export contains the sheets below. Cells are colour-coded:

| Colour | Who completes it |
|---|---|
| Yellow | Supplier |
| Purple | Security Consultant |
| Green | Security Operations Centre (SOC) |
| Light blue | MITRE text updated for current operating systems (hover for the original wording) |
| White / grey | Reference or calculated; do not edit |

| Sheet | Purpose | Completed by |
|---|---|---|
| **Guidance** | How to fill in the workbook, the meaning of each status, and examples of weak and strong answers. | – (read first) |
| **Summary** | Live totals: supplier answers, consultant assessments, SOC detection requirements, technique coverage overall and by tactic. | – (calculated) |
| **Project Details** | The details from Step I, plus platforms and number of techniques selected. | – |
| **Architecture Diagram** | Grey placeholder box: paste or insert the system's architecture diagram over it. | Supplier |
| **Mitigation Responses** | One row per control. The supplier gives the status, how it is implemented, evidence, how it is detected and logged, owner and target date. The consultant records an assessment (Adequate / Insufficient / Clarification requested) and a comment. Missing required cells turn red. | Supplier, then consultant |
| **SOC Detection Requirements** | Every selected technique, with a live **Detection required?** answer (section 6). The consultant can override it; the SOC tracks rule status, rule reference, log source, owner and target date. | Consultant and SOC |
| **Technique Guidance** | For each control, MITRE's explanation of how it applies to each selected technique. Filter by Mitigation ID to see what an answer must cover. | – (reference) |
| **Technique Coverage** | Every technique in the tool. "Selected in tool" (Yes/No), counts of each control state, and a **Coverage** rating (section 6). | – (calculated) |
| **Legacy Updates** | Every place where MITRE's text was updated from retired operating systems or products (for example Windows 10, EMET, WSUS) to the current baseline, with the original wording and the reason. | – (reference) |

### Supplier response statuses

| Status | Meaning |
|---|---|
| Implemented | In place across the whole system today. Evidence required. |
| Partially implemented | In place for part of the system. Say what is not covered; owner and target date required. |
| Planned | Scheduled but not yet in place. Owner and target date required. |
| Not implemented | Not in place and not planned. |
| Not applicable | Does not apply to this system. A justification is required. |
| Risk acceptance requested | The supplier asks for the risk to be accepted. Only the SRO can accept it; until then it is treated as a shortfall. |

---

## 5. Typical engagement workflow

1. **Design review:** work through Steps I–III with the supplier and agree the techniques in scope. Save the JSON.
2. **Issue:** export the supplier workbook and send it to the supplier.
3. **Supplier response:** the supplier completes the yellow cells on Mitigation Responses and adds an architecture diagram.
4. **Consultant review:**
   - Assess each answer in the purple cells. Mark vague or unevidenced answers **Insufficient**; they then do not count as in place.
   - Check the Summary and Technique Coverage sheets.
   - On SOC Detection Requirements, use **Consultant decision** to override the automatic outcome where needed, giving a reason.
5. **SOC handover:**
   - Filter SOC Detection Requirements → **Detection required?** to values beginning "Yes". That is the SOC's work list.
   - The SOC records rule status (Not started / In development / Deployed / Tested), the rule reference, log source, owner and target date in the green cells.
6. **Iterate:** as the supplier updates answers, coverage, the SOC list and the Summary update automatically. To change the technique selection, load the JSON, adjust it and export a new workbook.

---

## 6. How coverage and SOC detection are worked out

### Control states

Each control linked to a technique is classified from its status and the consultant's assessment on Mitigation Responses:

| Control state | When |
|---|---|
| In place | Implemented, and not assessed Insufficient |
| Not applicable | Not applicable, and not assessed Insufficient |
| Partly in place | Partially implemented, or Implemented but assessed Insufficient |
| Planned | Planned |
| Not in place | Not implemented, Risk acceptance requested, or Not applicable but assessed Insufficient |
| Unanswered | Status is empty |

### Technique rating (Technique Coverage) and SOC outcome

All of a technique's controls are considered, not just one. The first rule that matches applies:

| # | Condition | Coverage | SOC "Rule outcome (auto)" |
|---|---|---|---|
| 1 | MITRE lists no mitigation for the technique | Detected / Detection required / Not required (decision), from the SOC sheet | Yes – no MITRE mitigation |
| 2 | Any of its controls has an empty Status | Awaiting answers | Pending – awaiting supplier answers |
| 3 | Every control In place or Not applicable (at least one In place) | Mitigated | No – mitigated |
| 4 | Every control Not applicable | N/A | No – N/A |
| 5 | The only shortfalls are Planned controls | Planned | Yes – temporary coverage |
| 6 | No control is even partly in place | Gap | Yes – mitigation gap |
| 7 | Anything else (some protection, but not all) | Partially mitigated | Yes – partial control coverage |

**Detection required?** is the final answer:
- **Consultant decision "Required":** *Yes – consultant decision*.
- **Consultant decision "Not required":** *No – consultant decision*.
- **Consultant decision "Auto" (the default):** the automatic outcome above.

For techniques with no MITRE mitigation, Coverage shows **Detected** once the SOC rule is Deployed or Tested.

**Example:** T1021.008 (Direct Cloud VM Connections) has two controls, M1018 and M1042. If M1018 is Implemented:

| M1042 | Result |
|---|---|
| Not implemented | Partially mitigated / Yes – partial control coverage |
| Planned | Planned / Yes – temporary coverage |
| Not applicable | Mitigated / No – mitigated |
| Empty | Awaiting answers / Pending |

The rows on the SOC sheet never move or disappear when answers change, so the SOC's own entries stay lined up with the right technique.

---

## 7. Updating the MITRE ATT&CK data

The ATT&CK data is built into `index.html`. The scripts in `tools/` regenerate it when MITRE publishes a new version, and keep the find-and-replace rules that update legacy operating system wording. See [`tools/README.md`](tools/README.md) for the steps.

Edit `OS_BASELINE` in `tools/modernise.py` when your supported operating system baseline changes. It currently covers Windows 11, Windows Server 2019/2022/2025 and supported Linux distributions.

---

## 8. Troubleshooting

| Problem | What to do |
|---|---|
| "Excel library failed to load" | The ExcelJS library could not be downloaded. Check internet access (or that `cdn.jsdelivr.net` isn't blocked), or use **Export JSON** for now. |
| Can't continue past Step I or II | Project Name is required, and at least one platform must be ticked. |
| Technique selection changed unexpectedly | Selections change only when platforms are added or removed, or when **Reset techniques to match platforms** is used. Reload the saved JSON to restore. |
| "Skipped N unknown technique(s)" when loading JSON | Those techniques no longer exist in the current ATT&CK version (removed by MITRE) and could not be matched by ID. |
| Workbook figures don't update | Make sure calculation is set to Automatic in Excel (Formulas → Calculation Options). |
| A technique shows Pending | At least one of its controls on Mitigation Responses has no Status yet (rule 2 above). |
