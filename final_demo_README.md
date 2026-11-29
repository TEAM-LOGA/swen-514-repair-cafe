# Run the Reveal.js presentation

Deploy volunteer-demo mode in the approved environment before rehearsal. Copy **Website** from the latest successful run summary. With Node.js installed, run from the repo root:

```powershell
.\scripts\serve-demo.ps1 -SiteUrl <website-url>
```

Open http://localhost:3001/. The deck uses Reveal.js from jsDelivr. Use the arrow keys to advance and reveal details, **Esc** for overview, and **S** for speaker view and timing notes. Leave the local server running. On the live slide, sign in as the requester in the left pane and Volunteer A in the right. **R** reloads the panes and can restore existing sessions. Use **Log out** to end a session explicitly.

Rehearse the [application walkthrough](README.md#application-walkthrough) and budget six minutes for the live segment. Open the demo slide and verify both sessions before presenting. Confirm the requester SNS subscription in advance. Keep a separate browser profile on the deployed site as a fallback.
