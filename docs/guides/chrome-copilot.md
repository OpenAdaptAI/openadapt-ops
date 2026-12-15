---
description: >-
  Install the OpenAdapt Co-Pilot Chrome extension, stage form drafts inside your
  signed-in browser session, keep PHI local, and optionally pair the Native
  Messaging Host.
---

# Chrome Co-Pilot extension

OpenAdapt Co-Pilot is a Chrome extension that prepares form entries inside your
existing browser session and stops before the final submit click. You keep your
normal sign-in flow, review every draft in the tab, and decide what gets saved.

## 1. Install from the Chrome Web Store

Use the [OpenAdapt Co-Pilot listing](https://chromewebstore.google.com/detail/openadapt-co-pilot/bcpliibliddclnibacbjbmbpgffkjefd).

1. Open the Chrome Web Store link in Google Chrome and select **Add to Chrome**.
2. Confirm the extension prompt.
3. Pin **OpenAdapt Co-Pilot** in the Chrome toolbar so you can open the side
   panel on any tab.

## 2. Stage-Only (`DRAFT_TO_COMMIT`) in your signed-in session

Sign in to the portal as usual. Open the side panel and stage the form.
Check the account, record identifier and proposed values in the active tab.
Edit or discard an incorrect draft. In this mode you make the final click.

After submitting, check the saved values and reopen the record if needed.
See [How a save is checked](../explanation/verification.md).

## 3. Keep private fields local

The extension prepares the form in your Chrome session. The portal still
receives the fields you submit. Review [data handling](../security/data-handling.md)
before enabling any recording or external service.

## 4. Pair the Native Messaging Host (optional)

For local evidence capture, the host appends events to
`extension_evidence.jsonl`. On macOS or Linux, run the following from
an [OpenAdapt checkout](https://github.com/OpenAdaptAI/OpenAdapt).
Replace the path with your recording directory.

```bash
cd packages/flow
python chrome_extension/native_host/install_host.py \
  --browser chrome --recording /path/to/recording
```

Restart Chrome. For Windows registration or a development build, see
[the native host guide](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/flow/docs/CHROME_EXTENSION_NATIVE_HOST.md).
