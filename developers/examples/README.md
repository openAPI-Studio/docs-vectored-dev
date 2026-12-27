# Plugin examples

Complete plugins from the guides at https://docs.vectored.dev/developers/.
Each folder builds against the Go SDK unzipped beside this folder:

    work/
      plugin-sdk-go/        (plugin-sdk-go-1.10.0.zip)
      plugin-examples/      (this folder)

Build, sign and check one:

    cd plugin-examples/repo-rules
    pluginpack pack -dir . -key ../../keys/signing.key -out repo-rules.zip
    pluginpack verify -pkg repo-rules.zip -pub ../../keys/signing.pub

| Folder | Product | Shows |
|---|---|---|
| repo-rules | Depotex | Before and after events, settings, alerts |
| latest-version | Depotex | An AI tool that reads artifacts for the person calling |
| osv-lite | Depotex | The sbom.scan service, outbound HTTP, a secret, the key-value store, its own database |
| progress-bar | Wiki | A block in pages with settings the Wiki draws, the text search finds for it, converting imported macros |
| kudos | Wiki | A block with data of its own: data actions, its own database, live updates, a settings button |
| ticket-step | Wiki | An action for space automations that calls an issue tracker |

The data in these examples is fictional.
