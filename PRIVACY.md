# Privacy

The plugin sends the submitted prompt or authorized reference image URLs and the chosen settings to the fixed `https://api.acedata.cloud/tripo/generations` endpoint. Original task IDs or trace IDs go to `https://api.acedata.cloud/tripo/tasks`. A Dify provider credential authorizes both requests. The read-only credential check uses `https://api.acedata.cloud/v1/models`. Ace Data Cloud processes the submitted material and returns temporary or persistent asset links according to the Tripo service. [Ace Data Cloud privacy policy](https://platform.acedata.cloud/privacy)

Dify may retain workflow inputs and outputs, including returned download links. Share links only as intended. The plugin passes URL fields as data to the fixed API and returns authorized asset links as workflow values. The plugin sends one generation POST per run, sets network timeouts, disables redirects, and excludes raw upstream messages and credentials from errors.
