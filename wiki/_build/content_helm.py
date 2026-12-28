"""Admin guide: installing and running the Wiki with its Helm chart. Adapted
from depotex/_build/content_helm.py; keep in step with the published chart
(deploy/helm/wiki in the depotex repo)."""
from engine import H, P, UL, TABLE, NOTE, WARN, STEPS, CODE

HELM = [
    ("helm-chart", dict(
        label="Install with Helm", title="Install with Helm", icon="server",
        desc="Install, license, scale, upgrade and remove the Wiki on Kubernetes with its Helm chart, step by step",
        keywords=["helm", "chart", "kubernetes", "k8s", "values", "values.yaml", "prime-secrets", "install", "container images", "docker", "upgrade", "rollback", "uninstall", "statefulset", "ingress", "tls", "air-gapped", "eks", "aks", "gke"],
        blocks=[
            NOTE("**Where the chart comes from.** The chart is published at `oci://ghcr.io/openapi-studio/charts/wiki` from [github.com/openAPI-Studio/wiki-helm](https://github.com/openAPI-Studio/wiki-helm), and the images at `ghcr.io/openapi-studio/wiki-backend` and `ghcr.io/openapi-studio/wiki-frontend`. No sign-in is needed to download them. The chart's version is the Wiki version it installs."),
            P("The chart runs the Wiki's server (a StatefulSet) and web app (a Deployment), with PostgreSQL, Redis and MinIO built in for a quick start. Each of the three can be switched off for a managed service. The chart never creates secrets: a script that comes with it creates them first and writes the installation's keys to a file you keep. This page goes from an empty namespace to a running, licensed Wiki."),

            H("Requirements"),
            TABLE(["", "Needed"], [
                ["Kubernetes", "1.27 or later, with a default StorageClass (or set `storageClass` per volume)"],
                ["Tools", "`kubectl`, Helm 3.8 or later and `bash` on your workstation, with rights to create Secrets, StatefulSets, Services, Ingresses and NetworkPolicies in the namespace"],
                ["Ingress", "An ingress controller that passes WebSockets (Traefik, or your cloud's load balancer controller) and a DNS name for the Wiki; TLS from cert-manager or your own certificate"],
                ["Images", "Nodes that can pull from `ghcr.io` and Docker Hub, or a mirror of the images (see **Air-gapped** below)"],
                ["Licence", "Requested once you know the installation ID (step 5); see [Licensing](licensing.html)"],
                ["For a cluster", "A Pro licence or higher, Redis, and shared file storage (S3, MinIO, Azure or a ReadWriteMany volume)"],
            ]),
            P("The chart's resource requests are a small starting point (server 250m CPU and 512 MiB, limit 2 GiB; web app 100m and 256 MiB, limit 1 GiB). See [Sizing & performance](sizing.html) before production."),

            H("1. Get the chart"),
            CODE("""helm pull oci://ghcr.io/openapi-studio/charts/wiki --untar
cd wiki"""),
            P("This downloads the newest chart into a `wiki` folder: `values.yaml` (every option, with comments), `values-external.yaml` (the production example below) and `prime-secrets.sh`, the script that creates the secrets in step 3. There is no repository to add first: Helm reads `oci://` addresses directly. Add `--version X.Y.Z` for a given version."),

            H("2. Write your values"),
            P("Everything you don't set keeps the chart's default (see **Values reference** below)."),
            P("**To try it out**: built-in PostgreSQL, Redis and MinIO, one server."),
            CODE("""# my-values.yaml
publicUrl: https://wiki.example.com
ingress:
  className: traefik          # the name of your ingress class
  tls:
    enabled: true
    secretName: wiki-tls      # your certificate, or the one cert-manager writes"""),
            P("**In production**: managed PostgreSQL, Redis and S3, three servers (the chart's `values-external.yaml` is a fuller example)."),
            CODE("""publicUrl: https://wiki.example.com
backend:
  replicas: 3                 # a cluster: Pro licence and Redis
postgresql: { enabled: false }
redis: { enabled: false }
minio: { enabled: false }
storage:
  backend: s3
  bucket: my-wiki-files
  s3: { region: eu-west-1 }
ingress:
  className: traefik
  tls: { enabled: true, secretName: wiki-tls }"""),
            P("The ingress sends `/api` to the server, WebSockets included, and everything else to the web app. If your controller limits request bodies or closes idle connections, allow bodies of 201 MiB (videos on pages) and an hour of idle time (live editing) with its annotations."),
            P("**Air-gapped**: copy the chart (install from the `.tgz` that `helm pull` downloads) and the images (`wiki-backend` and `wiki-frontend` at the chart's `appVersion`, plus the built-in services' images) to your registry. Set `global.imageRegistry` to it (it goes in front of every image name) and `global.imagePullSecrets`."),

            H("3. Create the secrets"),
            CODE("""bash prime-secrets.sh init -n wiki -r wiki \\
  --public-url https://wiki.example.com"""),
            P("The script creates the namespace when it doesn't exist, generates every key and password, among them `CONFIG_ENCRYPTION_KEY`, stores them in the Secrets `wiki-app` and `wiki-infra`, and writes them to `wiki-wiki-wiki-install-keys.txt`, readable only by you."),
            TABLE(["Option", "Use"], [
                ["`-n`, `-r`", "Namespace and Helm release name (the release name is part of every resource name)"],
                ["`--public-url`", "The Wiki's address, as in `publicUrl`; the script writes the setup link with it"],
                ["`--database-url 'postgres://…'`", "A managed database instead of the built-in one; its role must own the database and have `CREATEROLE` (not superuser)"],
                ["`--database-url-standby 'postgres://…'`", "A second login for the managed database, so its passwords can be changed one at a time (see [Database password](database-credentials.html#two-logins))"],
                ["`--redis-url 'rediss://…'` / `--no-redis`", "A managed Redis, or none (one server only)"],
                ["`--storage-access-key`, `--storage-secret-key`", "Credentials for S3, an external MinIO or Azure (account name and key). Leave them out for S3 with an IAM role for the service account"],
                ["`--admin-password`", "Choose the first administrator's password instead of a generated one"],
                ["`--manifest`", "Print the Secrets instead of creating them: for Sealed Secrets, SOPS or [an external secret store](encryption-key.html#kubernetes-external-secrets)"],
                ["`--no-create-namespace`", "Stop with an error when the namespace doesn't exist"],
                ["`--force`", "Overwrite existing secrets. **Never on an installed Wiki**: a new `CONFIG_ENCRYPTION_KEY` makes every stored setting unreadable"],
            ]),
            WARN("Keep the keys file outside the cluster, with your database backups. It holds `CONFIG_ENCRYPTION_KEY`, the setup and recovery keys and the first administrator's password. Without the encryption key the Wiki can't start and its backups can't be restored."),

            H("4. Install"),
            CODE("""helm install wiki oci://ghcr.io/openapi-studio/charts/wiki -n wiki -f my-values.yaml
kubectl -n wiki get pods -w"""),
            P("The first start takes about a minute once the images are downloaded. Without a licence the server starts in setup mode."),

            H("5. License it and set it up"),
            P("Print the installation ID and send it to Vectored through [vectored.dev/#contact](https://vectored.dev/#contact) or support@vectored.dev:"),
            CODE("bash prime-secrets.sh installation-id -n wiki -r wiki"),
            P("When you have the licence file, set the Wiki up in one of two ways."),
            P("**Without a browser**: store the licence and upgrade once. The server then sets itself up with the database, Redis and storage from your values and the administrator from `setup.admin`."),
            CODE("""bash prime-secrets.sh license license.json -n wiki -r wiki
helm upgrade wiki oci://ghcr.io/openapi-studio/charts/wiki -n wiki -f my-values.yaml
kubectl -n wiki rollout status statefulset/wiki-backend"""),
            P("**In the browser**: open the link on the `SETUP_URL` line of the keys file and follow the [setup wizard](setup-wizard.html)."),
            P("Sign in at your address as `admin@example.com` (or the `setup.admin.email` you chose) with `ADMIN_PASSWORD` from the keys file; after the wizard, with the account you made there. Then add this to your values and run the same `helm upgrade` again, so the server stops receiving the setup key:"),
            CODE("""setup:
  mode: none"""),
            NOTE("The installation ID comes from the first server's identity, which comes from the release name. Don't rename the release of an installed Wiki, and keep `fullnameOverride` unchanged once set."),

            H("6. Check the installation"),
            UL([
                "`kubectl -n wiki get pods,pvc,ingress`: every pod `Running` and ready, every claim `Bound`.",
                "Open **Settings → Advanced → System check**. A **Live updates** warning means `/api/ws` doesn't reach the server; a **Forwarded headers** warning means the ingress controller's address isn't in `backend.trustedProxies`. The built-in MinIO also gives a warning that backups are kept in the installation's own storage: choose another target in **Settings → Backups**.",
                "Create a space and a page, put a picture on it and publish it.",
            ]),

            H("Values reference"),
            P("The options most installations touch. `values.yaml` in the chart has all of them, with comments."),
            TABLE(["Value", "Default", "Meaning"], [
                ["`publicUrl`", "`https://wiki.example.com`", "The address people open: links in emails, single sign-on, and the ingress host unless `ingress.host` is set"],
                ["`global.imageRegistry`, `global.imagePullSecrets`", "empty", "Your own registry, put in front of every image, and the secrets to pull from it"],
                ["`secrets.app`, `secrets.infra`", "`<release>-app`, `<release>-infra`", "Names of the Secrets, when they aren't the ones `prime-secrets.sh` creates"],
                ["`serviceAccount.annotations`", "empty", "For IAM roles (EKS IRSA, GKE Workload Identity)"],
                ["`setup.mode`", "`auto`", "`auto`: unattended once the licence is stored, the wizard until then. `passive`: always unattended. `wizard`: always the wizard. `none`: already set up"],
                ["`setup.admin.email`, `.name`", "`admin@example.com`, `Administrator`", "The first administrator in unattended setup"],
                ["`backend.replicas`", "`1`", "Servers. More than one is a cluster. With the wizard, keep 1 until setup has finished"],
                ["`backend.image.tag`, `frontend.image.tag`", "the chart's `appVersion`", "Set only to pin another version; `.digest` pins an exact image"],
                ["`backend.persistence.size`", "`10Gi`", "Each server's own data: its encrypted start file and log files. Never pages or uploads"],
                ["`backend.tmpSize`", "`10Gi`", "Room for temporary files on the node. Backups are put together here, so it must hold a compressed copy of the database and the stored files (twice that for an encrypted backup)"],
                ["`backend.scratch.enabled`, `.size`", "`false`, `50Gi`", "Use a volume for temporary files instead of the node's disk"],
                ["`backend.trustedProxies`", "loopback and private ranges", "Proxies whose `X-Forwarded-*` headers count; narrow it to your pod network"],
                ["`backend.env`, `frontend.env`", "`{}`", "Any other [environment variable](environment-variables.html), as `NAME: value`"],
                ["`backend.resources`, `frontend.resources`", "see `values.yaml`", "CPU and memory"],
                ["`backend.metrics.enabled`", "`false`", "[Prometheus metrics](monitoring.html) on port 9090, never through the ingress; `backend.metrics.serviceMonitor.enabled` for the Prometheus Operator"],
                ["`frontend.replicas`", "`2`", "Web app pods"],
                ["`ingress.enabled`, `.className`, `.annotations`, `.host`, `.tls`", "enabled, no TLS", "The ingress"],
                ["`ingress.backendPaths`", "`/api`", "Paths sent straight to the server"],
                ["`networkPolicy.enabled`", "`true`", "Only the server reaches PostgreSQL, Redis and MinIO"],
                ["`networkPolicy.ingressNamespaceSelector`", "`{}`", "Labels of the ingress controller's namespace; empty lets any namespace reach the server and web app"],
                ["`networkPolicy.backendInternetEgress`, `.extraEgress`", "`true`, `[]`", "Whether the server may reach the internet (single sign-on, email, webhooks, AI providers), and what else it may reach when it may not"],
                ["`postgresql.enabled`, `.persistence.size`", "`true`, `20Gi`", "Built-in PostgreSQL 17, one instance"],
                ["`redis.enabled`", "`true`", "Built-in Redis 7.4, one instance"],
                ["`minio.enabled`, `.persistence.size`", "`true`, `50Gi`", "Built-in MinIO, one instance"],
                ["`storage.backend`, `.bucket`", "`minio`, `wiki`", "`minio`, `s3`, `azure` or `local`; settings per kind are under `storage.minio`, `storage.s3`, `storage.azure` and `storage.local`"],
            ]),

            H("Scale to a cluster"),
            STEPS([
                "Check the licence|Pro or higher, with enough servers.",
                "Use Redis and shared storage|Built-in or managed Redis, and S3, MinIO, Azure or a ReadWriteMany volume.",
                "Scale|Set `backend.replicas` and run `helm upgrade`. The pods start one after another and join; **Settings → Clustering** lists them.",
            ]),

            H("Upgrade"),
            STEPS([
                "Read the notes|The [changelog](changelog.html).",
                "Back up|Run a backup in **Settings → Backups** and check that it finished.",
                "Upgrade|`helm upgrade wiki oci://ghcr.io/openapi-studio/charts/wiki --version X.Y.Z -n wiki -f my-values.yaml`. The new chart brings the matching images.",
                "Watch|`kubectl -n wiki rollout status statefulset/wiki-backend`. Servers restart one at a time, and the database is updated once, by the first new server.",
                "Check|The system check, and a page that opens and can be edited.",
            ]),
            P("What happens during an upgrade, and how to go back: [Upgrades & maintenance](upgrades.html)."),

            H("Change the database password"),
            P("The built-in PostgreSQL has two logins, so a password can be changed while the servers use the other one:"),
            CODE("bash prime-secrets.sh rotate-db -n wiki -r wiki"),
            P("Run it twice to change both. See [Database password](database-credentials.html)."),

            H("Uninstall"),
            CODE("helm uninstall wiki -n wiki"),
            P("This removes the pods, services and ingress. The volumes and the secrets **are kept**, so installing again with the same release name brings the same Wiki back. Delete them yourself when you mean to throw it away. Files in external storage are never touched."),

            H("Troubleshooting"),
            TABLE(["Symptom", "Cause and fix"], [
                ["`prime-secrets.sh`: Permission denied", "Run it with `bash prime-secrets.sh …`: Helm packages don't keep a file's permission to run"],
                ["Pods in `CreateContainerConfigError`", "The secrets don't exist, or have other names: run `prime-secrets.sh init` with the same `-n` and `-r`, or set `secrets.app` and `secrets.infra`"],
                ["Pod `Pending`", "A volume can't be made: no default StorageClass, or not enough space. Or no node has `backend.tmpSize` of free disk"],
                ["Server pod stays in its init step", "The built-in PostgreSQL isn't ready: check its pod and its volume"],
                ["Setup doesn't start on its own", "`setup.mode: auto` waits for the licence: run `prime-secrets.sh license …`, then `helm upgrade`"],
                ["The editor can't connect, or alerts arrive late", "`/api/ws` doesn't reach the server with WebSocket upgrades: keep `/api` in `ingress.backendPaths`, and allow upgrades on any proxy in front"],
                ["`413` on uploads", "The ingress controller limits request bodies: allow 201 MiB"],
                ["Every request answers `402`", "The licence expired or was issued for another installation ID: see [Licensing](licensing.html)"],
                ["The server starts in recovery mode", "Something it needs is wrong (database, encryption key, storage, Redis, licence): open the link from its log, see [Recovery mode](recovery.html)"],
            ]),
        ])),
]
