# Tripo 3D for Dify

> **Retired standalone Dify plugin.** Standalone Dify development and new submissions have ended. Existing installations can continue using the original plugin. The last author package is [v0.1.2](https://github.com/AceDataCloud/TripoDify/releases/tag/v0.1.2) and remains available for workspaces that allow local installation. For Tripo 3D, the maintained Marketplace entry is Ace Media and Tools. It has model creation and original-task retrieval tools. Install [Ace Media and Tools](https://marketplace.dify.ai/plugin/acedatacloud/ace_media), then reconnect the tool and credentials in a test copy before switching an existing workflow.

Create a Tripo 3D model or recover artifacts from an original Ace Tripo task. The plugin supports outputs from generation, model operations and animations, including model and preview links, formats and rig checks. [Plugin source](https://github.com/AceDataCloud/TripoDify)

## Setup

1. Install Tripo 3D by Ace Data Cloud in Dify. Use your workspace's authorized local package settings for a `.difypkg`.
2. Open **Tools → Tripo 3D by Ace Data Cloud → Authorize**. Enter a General application key with access to Tripo and the read-only model catalog. [Ace Data Cloud applications](https://platform.acedata.cloud/console/applications?utm_source=dify&utm_medium=referral&utm_campaign=evergreen) On the **General Application** card, if no key is shown, select **Create API Key**, then copy the key shown. For a separate key, use **Manage Keys → Create**.
3. Import a Workflow below or add a Tripo tool to an existing Workflow and select the authorized credential.

## Workflows

- **[Recover original task](https://github.com/AceDataCloud/TripoDify/blob/main/examples/recover-original-task.dify.yml)** accepts a trace ID and reads the task that was already created. To look up a UUID instead, set the tool's reference type to Task ID.
- **[Recover original tasks in order](https://github.com/AceDataCloud/TripoDify/blob/main/examples/recover-original-tasks.dify.yml)** accepts a JSON array of trace IDs. It collects each unique reference once and returns results in the input order, including repeated positions and unresolved entries.
- **[Generate and query the same task](https://github.com/AceDataCloud/TripoDify/blob/main/examples/generate-and-query.dify.yml)** submits one potentially billable generation and sends its `task_id` to the query tool. Generation accepts a text prompt, one authorized public HTTPS PNG or JPEG image, or up to four views in front, left, back, right order. Multi-view requires a front image and an additional view. Use `null` to skip an optional view.

The `status` output is `pending`, `completed`, `failed`, or `unresolved`. A completed model result yields `model_url`, `format`, optional `preview_url` and the full `assets` array. Existing rig-check tasks return `rig_checks`. A failed task includes a short error code. Task queries are read-only and free under the documented Tripo API. If a generation is still pending or a request times out, recover the original task rather than running generation again. [Tripo API documentation](https://docs.acedata.cloud/openapi/tripo.json) · [Current pricing and models](https://platform.acedata.cloud/documents/tripo)
