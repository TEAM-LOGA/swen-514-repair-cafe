# Fix-It Lab Repair CafÃ©

Fix-It Lab helps requesters and volunteer fixers document item repairs. Amazon Textract reads uploaded labels, and Amazon Bedrock drafts a handoff from repair notes for volunteer review.

## Presentation

[Fix-It Lab Repair Café — Final Demo](https://docs.google.com/presentation/d/1ZJ1Xnp2RbdiADHJc4QqTkoUiN2UZLXwZOhqcLFo94aY/edit)

## Architecture

[Deployed AWS architecture](docs/aws-architecture.png) uses S3 for the React site and private attachments, Cognito for authentication, API Gateway for JWT verification, Lambda for application logic, and DynamoDB for repair records. DynamoDB supports the status, requester and volunteer access patterns using indexes and on-demand capacity. Flexible records hold notes and AI results, with queries and filters for the supported search patterns. Step Functions runs extraction, SNS sends status email to confirmed subscribers, and CloudWatch captures operational logs. The frontend uses Amplifyâ€™s Cognito client library. GitHub Actions and Terraform deploy the infrastructure and publish the frontend to S3.

## Setup

Use the course AWS account, GitHub deployment environment and shared Terraform state bucket. Configure `AWS_REGION`, `TF_STATE_BUCKET` and `BEDROCK_MODEL_ARN` as Actions variables. Configure `TF_STATE_KEY` with `state/<environment>/terraform.tfstate` and the AWS credential secrets for that environment. Standard mode also needs `DEMO_COGNITO_USERS`, a secret JSON object mapping at least four addresses to passwords that meet the standard Cognito policy. The first two addresses in case-insensitive alphabetical order are the sample requesters. The third and fourth are assigned to Volunteers.

In GitHub Actions, open **Repair Cafe terraform_apply and terraform_destroy**, select **Run workflow**, choose `final-demo`, `terraform_apply` and the approved environment. For the classroom demo enable **volunteer_demo** and leave **admin_email** empty. Standard apply can optionally grant the supplied roster account Admins membership and subscribe it to admin alerts. The admin recipient confirms the SNS subscription in email. Keep the same mode for an existing state.

The clean volunteer apply in `OGxLuxuries` took **1m 37s** and created seven repairs. The preceding teardown took **2m**. Check the workflow conclusion and open **Website** in the successful run summary. [Clean apply](https://github.com/TEAM-LOGA/swen-514-repair-cafe/actions/runs/46305209205) Â· [Teardown](https://github.com/TEAM-LOGA/swen-514-repair-cafe/actions/runs/46305174444)

## Application walkthrough

1. Sign in as the requester and enter the email where you want status alerts. Select **Subscribe to updates** and confirm the AWS message in that inbox before testing delivery. If you originally subscribed to generic alerts, subscribe again to activate detailed messages showing the item, status change and next step.
2. Submit an item name, category and symptoms. Attach the [sample label](docs/demo-repair-label.png). An unsupported file such as a plain-text document should show an error before submission. For OCR, use a clear JPEG or PNG. Open the extracted text, review confidence, correct a line and save it.
3. Sign in as a volunteer in a separate browser profile. Search by item name, then **Claim** the repair. It moves to **Claimed**. Use **Release** to make an active repair available again. Set **In Progress** when work begins and save observations, diagnostics or repair steps.
4. Select **Open saved handoff**, then **Generate handoff draft**. Confirm that the text reflects the saved notes. Edit and approve the draft, then reopen it. With zero saved notes, the app asks you to save a note before invoking Bedrock. A model error leaves the previous draft available.
5. Mark the repair **Completed** or **Unresolved**. Check the confirmed inbox for an SNS message. Refresh the requesterâ€™s workspace, open the terminal outcome and acknowledge it. Use **My repair history** to filter completed and unresolved work. Sign out in both sessions.

The volunteer fixture includes `requester@repaircafe.com`, `requester-b@repaircafe.com`, `volunteer-a@repaircafe.com` and `volunteer-b@repaircafe.com`. Ask the team for the classroom demo credential. **Reading Light** belongs to the second requester and has two notes. The keyboard and fan show active work, the bicycle bell shows a completed and acknowledged repair, and the backpack zipper shows an unresolved repair.

[Requester workspace](docs/requester-workflow.png) Â· [Approved volunteer handoff](docs/volunteer-handoff.png)

## Troubleshooting and cleanup

- If the site cannot initialize, open the website URL from the successful run and check its sibling `config.json`. For local presentation panes, restart the presentation server with that URL after a rebuild.
- If a claim conflicts, refresh the list. For low-confidence OCR, use a better-lit photo and review the text. The UI automatically extracts the first successful attachment, and reopening a session does not restore prior OCR into the requester view.
- If a Bedrock draft fails, verify model availability in the selected Region and check the backend CloudWatch logs for the failure class. Retry from saved notes.
- If email is missing, check whether the subscription confirmation arrived and was clicked. Allow SNS time to apply its filter before testing another status update.
- To tear down, choose the same environment and mode and run `terraform_destroy`. This deletes application accounts, records and attachments. Check the successful **Destroy application infrastructure** step, the Terraform destroyed-resource count, and that the old website URL no longer serves the app. The course state bucket is shared infrastructure.

## Cost and development disclosure

The [AWS Pricing Calculator screenshot](presentation/aws-estimate.jpg) estimates **$9.89/month** and **$118.68 over 12 months** in US East (N. Virginia). It models 100 active users, 10,000 HTTP requests, 11,000 Lambda calls, 500 Textract pages, 500 OCR workflows, 2,000 SNS email deliveries, 5 GB S3, 1 GB DynamoDB with PITR, 1 GB log ingestion, and about 1,825 monthly Sonnet 4.6 handoffs at 600 input and 150 output tokens. It excludes taxes and models no incremental transfer charges. Bedrock is the main cost driver. Verify actual usage before budgeting and tear down course environments when finished.

The team used Codex for feature implementation. The team reports reviewing changes through manual application test runs and GitHub Actions deployment status checks. Actions history independently records setup and teardown. Browser verification after the clean deployment confirmed the Bedrock draft, edit, approval and reopen workflow.
