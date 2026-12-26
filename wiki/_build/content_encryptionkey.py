"""Encryption key page: keeping CONFIG_ENCRYPTION_KEY in AWS Secrets Manager or
Azure Key Vault. Keep in step with libs/platform/kernel/env.go and
libs/platform/config/crypto.go in the depotex repo. The same page is in the
other product's guide (depotex/_build/content_encryptionkey.py, which also
covers the Helm chart): change both."""
from engine import H, P, UL, TABLE, NOTE, STEPS, CODE

ENCRYPTION_KEY = [
    ("encryption-key", dict(
        label="Encryption key", title="Encryption Key", icon="lock",
        desc="What CONFIG_ENCRYPTION_KEY protects, and how to keep it in AWS Secrets Manager or Azure Key Vault on virtual machines, Docker or Kubernetes",
        keywords=["encryption key", "CONFIG_ENCRYPTION_KEY", "secret", "secrets manager", "aws secrets manager", "aws kms", "kms", "azure key vault", "key vault", "external secrets", "external secrets operator", "eso", "secrets store csi", "irsa", "workload identity", "managed identity", "instance role", "kubernetes", "systemd", "docker"],
        blocks=[
            H("Overview"),
            P("Every Wiki server needs `CONFIG_ENCRYPTION_KEY` to start. It encrypts the server's bootstrap file (the saved database address) and every credential the Wiki stores in its database: Redis, storage, email and single sign-on settings, the license, AI provider keys, webhook secrets, plugin secrets and the backup passphrase. Available on every license tier."),
            UL([
                "**Required on every start**, on every server, with the **same value** on all servers of one installation.",
                "**Chosen once.** It can't be changed on an installed instance: a server started with another value can't read its configuration and starts in [recovery mode](recovery.html), and a backup only restores with the key it was made with.",
                "**No way back.** If the key is lost, stored credentials and backups made with it can't be read by anyone, including Vectored.",
            ]),
            P("The Wiki reads the key from its environment. It doesn't call a key store itself, so you keep the key in the store your platform already uses and hand it to the server when it starts. This page shows how for AWS Secrets Manager and Azure Key Vault."),
            CODE("openssl rand -base64 32   # a new key: 32 random bytes"),

            H("Where to keep it"),
            TABLE(["You run the Wiki on", "Keep the key in", "How the server gets it"], [
                ["EC2, Azure virtual machines or your own hosts", "AWS Secrets Manager or Azure Key Vault", "[A start script reads it](#virtual-machines-and-docker) with the machine's own identity"],
                ["Kubernetes", "AWS Secrets Manager or Azure Key Vault", "[The External Secrets Operator](#kubernetes-external-secrets) copies it into the Secret the [Helm chart](helm-chart.html) reads"],
                ["Anywhere, without a cloud store", "Your password manager, or a file only the service can read", "The environment, as in [Install the Wiki](install.html)"],
            ]),
            P("Wherever it lives, keep a copy with your database backups: a backup restores only with its key."),

            H("Virtual machines and Docker"),
            P("Read the key from the store in the script that starts the server, signed in as the machine itself (an EC2 instance role, an Azure managed identity), so no cloud credentials are stored on it either."),
            CODE("""# AWS (the instance role needs secretsmanager:GetSecretValue on the secret,
# and kms:Decrypt on its key when it is encrypted with your own KMS key)
CONFIG_ENCRYPTION_KEY="$(aws secretsmanager get-secret-value \\
  --secret-id wiki/encryption-key --query SecretString --output text)"

# Azure (the managed identity needs the Key Vault Secrets User role)
az login --identity >/dev/null
CONFIG_ENCRYPTION_KEY="$(az keyvault secret show --vault-name my-vault \\
  --name wiki-encryption-key --query value -o tsv)\""""),
            P("With systemd, start the server through a small script that does this and then runs it, so the key is never written to disk:"),
            CODE("""#!/bin/sh
# /usr/local/bin/wiki-start  (root:wiki, mode 750)
set -eu
CONFIG_ENCRYPTION_KEY="$(aws secretsmanager get-secret-value \\
  --secret-id wiki/encryption-key --query SecretString --output text)"
export CONFIG_ENCRYPTION_KEY
exec /opt/wiki/wiki-server

# in the unit:  ExecStart=/usr/local/bin/wiki-start"""),
            P("In a container you build, run the same command in the shell that starts it and pass the variable through (`-e CONFIG_ENCRYPTION_KEY` with no value, or `CONFIG_ENCRYPTION_KEY: ${CONFIG_ENCRYPTION_KEY}` in a Compose file). Anyone who can use the Docker socket can still read it with `docker inspect`."),
            NOTE("If the store can't be reached, the server doesn't start: the script stops before it. Servers that are already running keep running, since they read the key only at start."),
            P("Key Vault secret names can't contain underscores: name the secret `wiki-encryption-key` and map it to `CONFIG_ENCRYPTION_KEY` as above."),

            H("Kubernetes: External Secrets"),
            P("The [Helm chart](helm-chart.html) reads `CONFIG_ENCRYPTION_KEY` and the server's other secrets from one Kubernetes Secret, the app secret (`<release>-app`, or the name in `secrets.app`). `prime-secrets.sh init` creates it for you. To keep the values in AWS Secrets Manager or Azure Key Vault instead, let the [External Secrets Operator](https://external-secrets.io) create that Secret, so the key never lives in your values files or in Git. The [Secrets Store CSI Driver](https://secrets-store-csi-driver.sigs.k8s.io) with secret sync works the same way."),
            STEPS([
                "Store the values|Create one secret in the store whose value is a JSON object with a field per variable: for the chart, every field of the app secret that `bash prime-secrets.sh init … --manifest` prints; with your own manifests, `CONFIG_ENCRYPTION_KEY`, `DATABASE_URL`, and `RECOVERY_TOKEN`, `PAGINATION_CURSOR_SECRET` or `SETUP_TOKEN` when you set them. Restrict who can read it to the cluster's identity and the people who administer the Wiki.",
                "Let the cluster read the store|Install the External Secrets Operator and create a `SecretStore` in the Wiki's namespace that signs in with the cluster's own identity: an IAM role for the service account on EKS, workload identity on AKS.",
                "Create the Secret from the store|Apply an `ExternalSecret` (below) and check it with `kubectl get externalsecret`: **SecretSynced** means the Secret exists.",
                "Read it in the server's pod|With the chart, name the Secret `<release>-app` or set `secrets.app: wiki-server`. With your own manifests, `envFrom: [{ secretRef: { name: wiki-server } }]` on the server container, or one `secretKeyRef` per variable.",
            ]),
            CODE("""apiVersion: external-secrets.io/v1
kind: SecretStore
metadata: { name: aws, namespace: wiki }
spec:
  provider:
    aws:
      service: SecretsManager
      region: eu-west-1
      auth:
        jwt:
          serviceAccountRef: { name: external-secrets-wiki }   # annotated with eks.amazonaws.com/role-arn
# Azure instead:
#   provider:
#     azurekv:
#       vaultUrl: https://my-vault.vault.azure.net
#       authType: WorkloadIdentity
#       serviceAccountRef: { name: external-secrets-wiki }   # annotated with azure.workload.identity/client-id
---
apiVersion: external-secrets.io/v1
kind: ExternalSecret
metadata: { name: wiki-server, namespace: wiki }
spec:
  refreshInterval: 1h
  secretStoreRef: { kind: SecretStore, name: aws }
  target:
    name: wiki-server
    creationPolicy: Owner
    deletionPolicy: Retain     # keep the Secret if the store can't be read
  dataFrom:
    - extract: { key: wiki/server }   # in Key Vault: wiki-server"""),
            P("To keep the encryption key under its own access rules, store it as a separate secret and map it with a `data` entry (`secretKey: CONFIG_ENCRYPTION_KEY`, `remoteRef: { key: wiki-encryption-key }`) next to `dataFrom`."),

            H("Living with a key in a store"),
            UL([
                "**Never change the encryption key in the store.** Servers read it when they start, so a new value does nothing until a server restarts, and then that server can't read the installation. Allow writes to that secret only to the people who administer the Wiki.",
                "**Protect it from deletion.** AWS Secrets Manager keeps a deleted secret for a recovery window (7 to 30 days): keep the longest. In Azure, turn on soft delete and purge protection for the vault. On Kubernetes, `deletionPolicy: Retain` keeps the Secret, so restarting pods keep working while you restore it.",
                "**Database passwords** can rotate in the store too: give the server the URL as a file instead, see [Database password → Secret managers](database-credentials.html#secret-managers).",
                "On Kubernetes the key also sits in the Secret and in the server's environment. Turn on encryption at rest for Secrets in your cluster (on EKS, envelope encryption with a KMS key; AKS encrypts etcd by default), and limit who can read Secrets in the namespace.",
            ]),

            H("If the key is lost or changed"),
            TABLE(["What happened", "What you see", "What to do"], [
                ["A server started with another key", "[Recovery mode](recovery.html): **Stored configuration** failed, wrong encryption key", "Restart it with the original key"],
                ["The key is in the store but changed there", "Servers that restart go into recovery mode; running ones keep working", "Put the original value back (from your backup records), then restart the servers that failed"],
                ["The key is lost everywhere", "Nothing that was encrypted with it can be read", "Set up a new installation with a new key. Backups made with the old key can't be restored into it"],
            ]),
        ],
    )),
]
