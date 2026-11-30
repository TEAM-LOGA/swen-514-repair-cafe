# Run the final demo presentation

Deploy volunteer-demo mode in the approved environment before rehearsal. Copy **Website** from the successful run summary. With Node.js installed, run from the repo root:

```powershell
.\scripts\serve-demo.ps1 -SiteUrl <website-url>
```

Open http://localhost:3001/. Use **Previous** and **Next** to move between objectives, or use the arrow keys when the deck has focus. The same live app stays open as you advance. Follow the role changes inside the app using **Log out** and **Log in**.

Before presenting:

- Have the requester and Volunteer A demo credentials ready. Start at slide 1 with the login form visible.
- Have [the sample label](docs/demo-repair-label.png) ready to attach. Use a unique item name and follow that request through the deck.
- As the requester, use **Subscribe to updates** with an inbox you can show. Confirm the AWS subscription in that inbox before rehearsal. Keep the inbox open in a separate tab for the SNS objective.
- Leave the local server running. See the [application walkthrough](README.md#application-walkthrough) for more detail.
