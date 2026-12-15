---
description: >-
  Install the OpenAdapt Desktop app on Windows, macOS, or Linux, grant the
  permissions recording needs, and check a first recording.
---

# Install the desktop app

Record a task on your computer and review the next run before it saves.
Connecting Desktop to [Cloud](deploy.md#openadapt-cloud) is optional.

## 1. Download and install

Choose your platform at [openadapt.ai/download](https://openadapt.ai/download).
The [Desktop 0.35.6 release](https://github.com/OpenAdaptAI/OpenAdapt/releases/tag/openadapt-desktop-v0.35.6)
includes six native installers.

| System | File | Build |
|---|---|---|
| macOS Apple silicon | arm64 `.dmg` | Ad hoc signature, no Apple notarization |
| macOS Intel | x86_64 `.dmg` | Ad hoc signature, no Apple notarization |
| Windows x64 | `.msi` or `.exe` | No publisher signature |
| Linux x64 | `.AppImage` or `.deb` | GitHub attestation |

Download `SHA256SUMS` from the same release. [Check the SHA-256 digest](../security/release-integrity.md#check-a-download)
for the exact filename before opening it. Stop if the digest differs.

## 2. Grant permissions

=== "macOS"

    OpenAdapt needs three permissions: **Screen Recording** to capture the
    screen, **Accessibility** to observe and replay input, and **Input
    Monitoring** to record keyboard and mouse input from desktop apps.

    1. Open **System Settings**.
    2. Go to **Privacy & Security → Screen Recording** and turn on OpenAdapt.
    3. Go to **Privacy & Security → Accessibility** and turn on OpenAdapt.
    4. Go to **Privacy & Security → Input Monitoring** and turn on OpenAdapt.
    5. Quit and reopen OpenAdapt. macOS applies a new Screen Recording
       permission only after the app restarts.

    If OpenAdapt isn't listed, select **+** and add it from `/Applications`.
    If a recording doesn't start and shows "Input Monitoring permission is
    required", turn on Input Monitoring and start again.

=== "Windows"

    Ordinary windows need no permission. Windows blocks an app from seeing or
    driving a window that runs as administrator. If the app you want to
    record runs as administrator, run OpenAdapt as administrator too.
    Otherwise that window records blank and input is ignored.

=== "Linux"

    Recording and replay of native apps use the AT-SPI accessibility service
    on X11. Run `openadapt doctor --backend linux` to see which system
    packages are missing.

## 3. Check a first recording

Record a few seconds of any app, then stop. If the frames show your screen,
the permissions are right. If they're blank, recheck step 2 and restart the
app. [Troubleshoot](troubleshoot.md) covers other first-week problems.

## Approving saves

When a run waits before a save, OpenAdapt Desktop shows the filled form and
local Before/After step screenshot previews (with a one-click blur/privacy
toggle in **Watch Run**). Approve to save exactly what you see, or decline
with a reason. On macOS, approvals can be signed with a key held behind Touch
ID so Flow never sees the raw key. For CLI runs, answer waiting saves with
`openadapt flow item-approval`; see
[Run a workflow](run.md#3-choose-how-saves-are-approved).
