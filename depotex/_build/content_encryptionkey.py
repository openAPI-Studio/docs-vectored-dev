"""Encryption key page: keeping CONFIG_ENCRYPTION_KEY in AWS Secrets Manager or
Azure Key Vault. Keep in step with libs/platform/kernel/env.go,
libs/platform/config/crypto.go and deploy/helm (the app secret's keys) in the
depotex repo. The same page is in the other product's guide
(wiki/_build/content_encryptionkey.py): change both."""
from engine import H, P, UL, OL, TABLE, NOTE, WARN, STEPS, CODE

ENCRYPTION_KEY = [
    ("encryption-key", dict(
        label="Encryption key", title="Encryption Key", icon="lock",
        desc="What CONFIG_ENCRYPTION_KEY protects, and how to keep it in AWS Secrets Manager or Azure Key Vault on Kubernetes, Docker or virtual machines",
        keywords=["encryption key", "CONFIG_ENCRYPTION_KEY", "secret", "secrets manager", "aws secrets manager", "aws kms", "kms", "azure key vault", "key vault", "external secrets", "external secrets operator", "eso", "secrets store csi", "irsa", "workload identity", "managed identity", "instance role", "helm", "kubernetes", "systemd", "docker"],
        blocks=[
            H("Overview"),
            P("Every Depotex server needs `CONFIG_ENCRYPTION_KEY` to start. It encrypts the server's bootstrap file (the saved database address) and every credential Depotex stores in its database: Redis, storage, email and single sign-on settings, the license, webhook secrets and headers, plugin secrets, the backup passphrase and the backup signing key. Available on every license tier."),
            UL([
                "**Required on every start**, on every server, with the **same value** on all servers of one installation.",
                "**Chosen once.** It can't be changed on an installed instance: a server started with another value can't read its configuration and starts in [recovery mode](recovery.html), and a backup only restores with the key it was made with.",
                "**No way back.** If the key is lost, stored credentials and backups made with it can't be read by anyone, including Vectored.",
            ]),
            P("Depotex reads the key from its environment. It doesn't call a key store itself, so you keep the key in the store your platform already uses and hand it to the server when it starts. This page shows how for AWS Secrets Manager and Azure Key Vault."),
            CODE("openssl rand -base64 32   # a new key: 32 random bytes"),

            H("Where to keep it"),
            TABLE(["You run Depotex on", "Keep the key in", "How the server gets it"], [
                ["Kubernetes with the Helm chart", "AWS Secrets Manager or Azure Key Vault", "[The External Secrets Operator](#kubernetes-external-secrets) copies it into the chart's app secret"],
                ["Docker, Compose, EC2 or Azure virtual machines", "AWS Secrets Manager or Azure Key Vault", "[A start script reads it](#docker-and-virtual-machines) with the machine's own identity"],
                ["Anywhere, without a cloud store", "The keys file `prime-secrets.sh` writes, or your password manager", "The chart's app secret, or the environment"],
            ]),
            P("Wherever it lives, keep a copy with your database backups: a backup restores only with its key."),

            H("Kubernetes: External Secrets"),
            P("The [Helm chart](helm-chart.html) reads `CONFIG_ENCRYPTION_KEY` and the other server secrets from one Kubernetes Secret, the app secret (`<release>-app`, or the name in `secrets.app`). The [External Secrets Operator](https://external-secrets.io) can create that Secret from AWS Secrets Manager or Azure Key Vault and keep it in step, so the values never live in your values files or in Git. The [Secrets Store CSI Driver](https://secrets-store-csi-driver.sigs.k8s.io) with secret sync works the same way."),
            STEPS([
                "Generate the values|Run `bash prime-secrets.sh init -n depotex -r depotex --public-url https://depotex.example.com --manifest` with your usual options. It prints the Secret manifests instead of creating them, and still writes the keys file. You copy the values from the app secret into your store in the next step; the infra secret (built-in PostgreSQL, Redis, MinIO) can stay a plain Secret: `kubectl apply` that part of the output.",
                "Store them|Create one secret in the store whose value is a JSON object with one field per key of the app secret (below). Restrict who can read it to the cluster's identity and the people who administer Depotex.",
                "Let the cluster read the store|Install the External Secrets Operator and create a `SecretStore` in the `depotex` namespace that signs in with the cluster's own identity: an IAM role for the service account on EKS, workload identity on AKS (examples below).",
                "Create the app secret from the store|Apply an `ExternalSecret` whose target is the app secret's name (example below). Check it with `kubectl -n depotex get externalsecret`: **SecretSynced** means the Secret exists.",
                "Install or upgrade the chart|`helm upgrade --install depotex oci://ghcr.io/openapi-studio/charts/depotex -n depotex -f my-values.yaml`. Set `secrets.app` only when the target has another name than `<release>-app`.",
            ]),
            P("The keys the app secret holds:"),
            TABLE(["Key", "Needed"], [
                ["`CONFIG_ENCRYPTION_KEY`, `RECOVERY_TOKEN`, `PAGINATION_CURSOR_SECRET`", "Always"],
                ["`DATABASE_URL`", "Always; `DATABASE_URL_STANDBY` too when you use [two logins](database-credentials.html#two-logins)"],
                ["`SETUP_TOKEN`", "Until `setup.mode: none`"],
                ["`ADMIN_PASSWORD`, `REDIS_URL`, `STORAGE_ACCESS_KEY`, `STORAGE_SECRET_KEY`, `DEPOTEX_LICENSE`", "Unattended setup (`setup.mode: auto` or `passive`) only; `REDIS_URL` and the storage keys only when you use them"],
            ]),

            H("AWS Secrets Manager"),
            P("Store the JSON as one secret, for example `depotex/app`. The role the operator uses needs `secretsmanager:GetSecretValue` on that secret only (and `kms:Decrypt` on its key, when the secret is encrypted with your own KMS key)."),
            CODE("""apiVersion: external-secrets.io/v1
kind: SecretStore
metadata: { name: aws, namespace: depotex }
spec:
  provider:
    aws:
      service: SecretsManager
      region: eu-west-1
      auth:
        jwt:
          serviceAccountRef: { name: external-secrets-depotex }   # annotated with eks.amazonaws.com/role-arn
---
apiVersion: external-secrets.io/v1
kind: ExternalSecret
metadata: { name: depotex-app, namespace: depotex }
spec:
  refreshInterval: 1h
  secretStoreRef: { kind: SecretStore, name: aws }
  target:
    name: depotex-app          # the chart's app secret: <release>-app
    creationPolicy: Owner
    deletionPolicy: Retain     # keep the Secret if the store can't be read
  dataFrom:
    - extract: { key: depotex/app }"""),

            H("Azure Key Vault"),
            P("Key Vault secret names can't contain underscores, so store the JSON as one secret, for example `depotex-app`, and let the operator unpack it. The managed identity the operator uses needs the **Key Vault Secrets User** role on the vault."),
            CODE("""apiVersion: external-secrets.io/v1
kind: SecretStore
metadata: { name: azure, namespace: depotex }
spec:
  provider:
    azurekv:
      vaultUrl: https://my-vault.vault.azure.net
      authType: WorkloadIdentity
      serviceAccountRef: { name: external-secrets-depotex }   # annotated with azure.workload.identity/client-id
---
apiVersion: external-secrets.io/v1
kind: ExternalSecret
metadata: { name: depotex-app, namespace: depotex }
spec:
  refreshInterval: 1h
  secretStoreRef: { kind: SecretStore, name: azure }
  target:
    name: depotex-app
    creationPolicy: Owner
    deletionPolicy: Retain
  dataFrom:
    - extract: { key: depotex-app }"""),
            P("To keep the encryption key under its own access rules, store it as a separate secret and map it with a `data` entry (`secretKey: CONFIG_ENCRYPTION_KEY`, `remoteRef: { key: depotex-encryption-key }`) next to `dataFrom`."),

            H("Living with a synced secret"),
            UL([
                "**The store is now the source.** The operator puts back what the store holds at every refresh. `prime-secrets.sh license` and `prime-secrets.sh rotate-db` write the Kubernetes Secret directly: after either, copy the new value (`DEPOTEX_LICENSE`, `DATABASE_URL`) into the store before the next refresh, or the old one comes back.",
                "**Never change the encryption key in the store.** Servers read it when they start, so a new value does nothing until a pod restarts, and then that pod can't read the installation. Allow writes to that secret only to the people who administer Depotex.",
                "**Protect it from deletion.** AWS Secrets Manager keeps a deleted secret for a recovery window (7 to 30 days): keep the longest. In Azure, turn on soft delete and purge protection for the vault. `deletionPolicy: Retain` keeps the Kubernetes Secret, so running and restarting pods keep working while you restore it.",
                "**Database passwords** can rotate in the store too: give the server the URL as a file instead (`backend.database.secretAsFile: true`), see [Database password → Secret managers](database-credentials.html#secret-managers).",
                "The key also sits in the Kubernetes Secret and in the server's environment. Turn on encryption at rest for Secrets in your cluster (on EKS, envelope encryption with a KMS key; AKS encrypts etcd by default), and limit who can read Secrets in the namespace.",
            ]),

            H("Docker and virtual machines"),
            P("Without Kubernetes, read the key from the store in the script that starts the server, signed in as the machine itself (an EC2 instance role, an Azure managed identity), so no cloud credentials are stored on it either."),
            CODE("""# AWS (the instance role needs secretsmanager:GetSecretValue on the secret)
CONFIG_ENCRYPTION_KEY="$(aws secretsmanager get-secret-value \\
  --secret-id depotex/encryption-key --query SecretString --output text)"

# Azure (the managed identity needs Key Vault Secrets User)
az login --identity >/dev/null
CONFIG_ENCRYPTION_KEY="$(az keyvault secret show --vault-name my-vault \\
  --name depotex-encryption-key --query value -o tsv)\""""),
            P("With systemd, start the server through a small script that does this and then runs it, so the key is never written to disk:"),
            CODE("""#!/bin/sh
# /usr/local/bin/depotex-start  (root:depotex, mode 750)
set -eu
CONFIG_ENCRYPTION_KEY="$(aws secretsmanager get-secret-value \\
  --secret-id depotex/encryption-key --query SecretString --output text)"
export CONFIG_ENCRYPTION_KEY
exec /opt/depotex/server

# in the unit:  ExecStart=/usr/local/bin/depotex-start"""),
            P("With Docker or Compose, run the same command in the shell that starts the container and pass the variable through (`-e CONFIG_ENCRYPTION_KEY` with no value, or `CONFIG_ENCRYPTION_KEY: ${CONFIG_ENCRYPTION_KEY}` in the Compose file). Anyone who can use the Docker socket can still read it with `docker inspect`."),
            NOTE("If the store can't be reached, the server doesn't start: the script stops before it. Servers that are already running keep running, since they read the key only at start."),

            H("If the key is lost or changed"),
            TABLE(["What happened", "What you see", "What to do"], [
                ["A server started with another key", "[Recovery mode](recovery.html): **Stored configuration** failed, wrong encryption key", "Restart it with the original key"],
                ["The key is in the store but changed there", "Pods that restart go into recovery mode; running ones keep working", "Put the original value back (from the keys file or your backup records), then restart the pods that failed"],
                ["The key is lost everywhere", "Nothing that was encrypted with it can be read", "Set up a new installation with a new key. Backups made with the old key can't be restored into it"],
            ]),
        ],
    )),
]
