"""Docker & Kubernetes page: the container images and the Helm chart. Keep in
step with the published images and chart."""
from engine import H, P, UL, OL, TABLE, NOTE, WARN, STEPS, CODE

KUBERNETES = [
    ("kubernetes", dict(
        label="Docker &amp; Kubernetes", title="Docker &amp; Kubernetes", icon="grid",
        desc="Run Depotex from its container images, on Kubernetes with the Helm chart",
        keywords=["docker", "kubernetes", "k8s", "helm", "chart", "container", "image", "distroless", "statefulset", "prometheus", "servicemonitor", "metrics",
                  "minio", "postgresql", "redis", "ingress", "secrets", "sealed secrets", "sops", "network policy", "install"],
        blocks=[
            P("Depotex ships as two container images: the server (API) and the web app. A Helm chart deploys them on Kubernetes, with PostgreSQL, Redis and MinIO built in, and each of them can be switched off for a managed service. A script creates every Kubernetes Secret outside the chart, and writes the installation's keys to a private file you keep."),

            H("The images"),
            UL([
                "**Server:** one program on a minimal base image, with no shell or package manager, plus the PostgreSQL client tools `pg_dump` and `pg_restore` 18 for [backups](backups.html) (they work with PostgreSQL 18 and older). It runs as an unprivileged user (UID 65532) and needs only its data folder and `/tmp` writable.",
                "**Web app:** the Next.js server on the same kind of base image.",
                "Neither image contains a key, licence or configuration: they come from the environment at run time. Running the server image yourself (plain Docker, Compose), give it `CONFIG_ENCRYPTION_KEY`, `DATABASE_URL` on first start and `FRONTEND_URL`, the address people open: the setup and recovery links in its log start with it. The Helm chart sets `FRONTEND_URL` from `publicUrl`.",
            ]),
            P("The images are published on GitHub Packages, one tag per Depotex version (`X.Y.Z`, and `X.Y` for the newest patch of a release). No sign-in is needed to pull them:"),
            CODE("""docker pull ghcr.io/openapi-studio/depotex-backend:1.0.0
docker pull ghcr.io/openapi-studio/depotex-frontend:1.0.0"""),
            P("To use your own registry (air-gapped, or to scan images before use), copy them there and set `global.imageRegistry` in the chart's values. Pin a version tag, never `latest`."),

            H("Install on Kubernetes"),
            P("You need `kubectl` and Helm 3, a namespace, an ingress controller for the Depotex address, and a licence (the licence is bound to the installation ID, which you read after the first start)."),
            STEPS([
                "Create the namespace and the secrets|`helm pull oci://ghcr.io/openapi-studio/charts/depotex --untar` downloads the chart with its `prime-secrets.sh` script. `kubectl create namespace depotex`, then `bash prime-secrets.sh init -n depotex -r depotex --public-url https://depotex.example.com` (`init` also creates the namespace when it's missing; `--no-create-namespace` turns that off). It generates every password and key, creates the Secrets in the namespace, and writes `depotex-<namespace>-<release>-install-keys.txt` (readable only by you). Add `--database-url`, `--redis-url` (or `--no-redis`) and the `--storage-*-key` options to use managed services instead of the built-in ones.",
                "Install the chart|`helm install depotex oci://ghcr.io/openapi-studio/charts/depotex -n depotex -f my-values.yaml`, with at least `publicUrl`. Without a licence yet, Depotex starts the setup wizard.",
                "Get the licence|`prime-secrets.sh installation-id -n depotex -r depotex` prints the installation ID (and records it in the keys file). Request a licence for it, then store it: `prime-secrets.sh license license.json -n depotex -r depotex`.",
                "Finish setup|`helm upgrade` with the same values. With the licence in the secret, Depotex sets itself up unattended from the values (administrator, database, Redis, storage). Or open the setup link from the keys file and use the wizard.",
                "After setup|Set `setup.mode: none` and upgrade once more: the server then no longer gets the setup key.",
            ]),
            WARN("Keep the keys file safe, outside the cluster. It holds `CONFIG_ENCRYPTION_KEY`, the setup and recovery keys and the first administrator's password. Depotex's stored settings can only be read with that encryption key: never run `init --force` on an installed instance, and back the key up with your database backups."),
            P("To keep secrets in Git (Sealed Secrets, SOPS or an external secret store), run `init --manifest`: it prints the Secret manifests instead of creating them."),

            H("First-boot setup"),
            TABLE(["`setup.mode`", "What happens"], [
                ["`auto` (default)", "Unattended setup once the licence is stored in the secret; the setup wizard until then"],
                ["`passive`", "Unattended setup from the values and the secrets"],
                ["`wizard`", "Open `<address>/setup?token=<setup key>` and fill it in (see [Install Depotex](install.html))"],
                ["`none`", "Already set up: no setup file, and the server no longer receives the setup key"],
            ]),

            H("Built-in or managed services"),
            TABLE(["Service", "Built in", "Managed instead"], [
                ["PostgreSQL", "`postgresql.enabled: true`: a database owned by a non-superuser role that may create the roles plugins need", "`postgresql.enabled: false` and `init --database-url 'postgres://…'` (RDS, Cloud SQL, Azure Database…)"],
                ["Redis", "`redis.enabled: true`: password set, admin commands disabled", "`redis.enabled: false` and `init --redis-url …`, or `--no-redis` for a single node"],
                ["Artifact storage", "`minio.enabled: true`: MinIO with the bucket and a user that can only use that bucket", "`storage.backend`: `s3`, `minio` (an external endpoint), `azure`, or `local` with a ReadWriteMany claim (`storage.local.existingClaim`) mounted on every server pod"],
            ]),
            P("The built-in services are single instances. For high availability use managed ones; the chart's `values-external.yaml` is an example with managed PostgreSQL, Redis and S3, three server replicas and TLS."),

            H("Clustering"),
            UL([
                "The server runs as a StatefulSet: each pod keeps its name, because Depotex derives a server's identity, and the installation ID your licence is bound to, from it. Don't rename the release of an installed instance.",
                "More than one server replica (`backend.replicas`) is a cluster: it needs a Pro licence or higher, Redis, and shared storage. Start with one replica until setup has finished; pods start one after another. See [Single Node & Cluster](deployment-modes.html).",
                "The web app (`frontend.replicas`, 2 by default) is stateless.",
            ]),

            H("Network and security"),
            UL([
                "The ingress sends the API (`/api`, live updates at `/api/ws` included) straight to the server and everything else to the web app, which forwards package-manager traffic. The server trusts the forwarded headers of the addresses in `backend.trustedProxies` only: keep your ingress controller's pod network in it. Set `ingress.className`, `ingress.tls` and your controller's annotations; for large uploads, raise its body size and timeouts (the values file shows the nginx annotations).",
                "Every pod runs as a non-root user with all capabilities dropped, a read-only root filesystem and no Kubernetes API token.",
                "Network policies (`networkPolicy.enabled`) let only the server reach PostgreSQL, Redis and MinIO, and only the ingress controller reach the apps. The server may reach the internet by default (upstream registries, single sign-on, email, webhooks); set `networkPolicy.backendInternetEgress: false` to allow only DNS, the built-in services and `extraEgress`.",
                "The web app never receives the setup or recovery key.",
                "With the ingress enabled the web app runs with `FRONTEND_BEHIND_PROXY=true`, so the client address the ingress controller sets reaches the server; the network policy keeps everything but the controller away from the web app. Behind a proxy of your own instead, set `frontend.env.FRONTEND_BEHIND_PROXY: \"true\"` only if that proxy sets the forwarded headers.",
            ]),

            H("Monitoring"),
            P("Set `backend.metrics.enabled: true` to expose each server pod's [Prometheus metrics](monitoring.html) on port 9090 (`backend.metrics.port`). The port is on the server's Service, never on the ingress, and the network policy lets Prometheus reach it: set `backend.metrics.prometheusNamespaceSelector` (for example `kubernetes.io/metadata.name: monitoring`) to allow only its namespace. With the Prometheus Operator, `backend.metrics.serviceMonitor.enabled: true` adds a ServiceMonitor (`interval`, `scrapeTimeout` and `labels` for your Prometheus's selector)."),
            CODE("""backend:
  metrics:
    enabled: true
    prometheusNamespaceSelector:
      kubernetes.io/metadata.name: monitoring
    serviceMonitor:
      enabled: true
      labels: { release: prometheus }"""),
            P("Rate limits and download quotas are shared by the server pods through Redis; tune them in **Settings → Security → Rate limits** or with `backend.env` (see [Rate limits](rate-limits.html#environment-variables)). Keep `backend.trustedProxies` covering the web app's and the ingress controller's pod addresses, or every visitor shares one address and one budget."),

            H("Test environment"),
            P("`values-dev.yaml` (with `init --dev`) adds MailHog to catch email, Keycloak with an OIDC and a SAML client, OpenLDAP with test users and groups, and a mock Okta, and the chart's `scripts/dev-port-forward.sh` opens them on localhost."),
            WARN("Never use the test environment in production: it has test users, plain HTTP and relaxed security settings."),

            H("Backups"),
            P("The server stages each [backup](backups.html) in the pod's `/tmp` before writing it to storage. The chart gives `/tmp` 20 GiB, shared with image and package inspection (up to 4 GiB compressed and 16 GiB unpacked per image) and vulnerability data files: set `backend.tmpSize` larger than a compressed dump of your database plus the platform files and those two limits, or point `BACKUP_TEMP_DIR` (in `backend.env`) at a larger volume. Back up the artifact storage itself with your storage platform's tools."),
            P("The server is told the size of `/tmp` (`TEMP_SPACE_LIMIT`, set by the chart from `tmpSize`). A scan that doesn't fit in what is left waits and is tried again, and the system check **Temporary space for scans** warns when `/tmp` is smaller than one full-size scan. The pod requests the same amount of ephemeral storage, so it is scheduled only on a node that has it. On small nodes, lower `tmpSize` together with `IMAGE_SCAN_MAX_BYTES` and `IMAGE_SCAN_MAX_UNPACKED`; for images larger than a node can hold, set `backend.scratch.enabled: true` to mount `/tmp` from a volume of its own (`backend.scratch.size`, 50 GiB by default)."),
            CODE("""backend:
  tmpSize: 40Gi"""),

            H("Upgrades"),
            P("`helm upgrade` to the new chart version, which installs the matching images. Server pods restart one at a time; database changes run once, on the first server to start."),
        ],
    )),
]
