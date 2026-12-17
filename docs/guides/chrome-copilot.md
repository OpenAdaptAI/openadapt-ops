---
description: >-
  Inspect a form, review a draft and record a test task in Chrome.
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

## 2. Inspect a form

1. Open a test form in Chrome.
2. Open the OpenAdapt side panel.
3. Select **Inspect this page**.
4. Compare the detected fields and Submit buttons with the page.

Inspection runs locally and works without the local engine.

<span id="2-stage-only-draft_to_commit"></span>

## 3. Review a draft before submitting

Connect the local engine and start a workflow configured for the form.
In the active tab, check the account, record identifier and proposed
values. Edit or discard an incorrect draft. You make the final click.

<span id="3-keep-private-fields-local"></span>

The portal receives the fields you submit. Check the saved values and
[reopen the record](../explanation/verification.md) if needed. Review
[data handling](../security/data-handling.md) before recording.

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

## Record a test form

1. After pairing the host, open the side panel and select **Check connection**.
2. Once connected, open a disposable test form and select **Start Recording**.
3. Enter synthetic values, submit the form and reopen the saved record.
4. Select **Stop Recording**.
5. Check that `extension_evidence.jsonl` in the configured recording
   directory contains events from this session.

Before [building a pack](openadapt-kernel.md#prepare-a-test-recording),
check that the recording contains the fields and page text the kernel
needs. Keep the matching inputs in `dossier.json` beside the recording.
