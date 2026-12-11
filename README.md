# Service Monitor

A mobile-friendly dashboard for monitoring ordinary public website availability.
This project does **not** discover, test, relay, or generate VPN/proxy nodes or subscriptions.

## Features
- Checks only the explicitly configured HTTP(S) websites in `targets.json`
- Records HTTP status, response time, and check time
- GitHub Actions scheduled checks
- GitHub Pages dashboard

## Setup
1. Create a GitHub repository named `VPN-Gate-Monitor`.
2. Upload all files in this folder to the repository's default branch.
3. In **Settings → Pages**, set **Build and deployment** to **GitHub Actions**.
4. In **Settings → Actions → General → Workflow permissions**, enable read/write permissions.
5. Wait for the `Monitor services` workflow to run, then open the Pages URL shown in the Pages settings.

## Add or remove monitored sites
Edit `targets.json`. Only add websites you own or are authorized to monitor. Keep the list small and use reasonable check intervals.

## Local preview
Open `index.html` in a browser. It will show sample data until `data/status.json` is generated.
