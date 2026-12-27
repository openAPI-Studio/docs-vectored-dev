"""Post-quantum security page: the key exchange of SSL/TLS connections, and strict
mode at the reverse proxy. Keep in step with deploy/reverse-proxy (strict-tls.*
and its README) in the depotex repo. The same page is in the other products'
guides (depotex/_build and wiki/_build): change all three."""
from engine import H, P, UL, TABLE, NOTE, WARN, STEPS, CODE

POST_QUANTUM = [
    ("post-quantum-security", dict(
        label="Post-quantum security", title="Post-quantum security", icon="shield",
        desc="Which connections are protected against future quantum computers, and how to accept only those",
        keywords=["post-quantum", "quantum", "pqc", "tls", "ssl", "x25519mlkem768", "ml-kem", "key exchange", "caddy", "nginx", "traefik", "strict tls"],
        blocks=[
            P("A large quantum computer could one day break the key exchange most SSL/TLS connections have used until now. Someone who records traffic today could read it then. The answer is a **hybrid** key exchange, X25519MLKEM768: a classic one and a post-quantum one together, so a connection stays private as long as either holds. Agile Planner needs no setting or licence for it."),
            H("What is protected"),
            TABLE(["Connection", "Post-quantum"], [
                ["Browsers and other clients to your public address", "Yes, when your reverse proxy and the client both support it (below)"],
                ["The Agile Planner server to Redis over TLS, S3 storage, AI providers, webhooks, email and identity providers", "Yes, whenever the other side supports it"],
                ["Plugin packages", "Yes: signed with Ed25519 and ML-DSA-65 together, and both must be valid"],
                ["Backups", "Yes: every backup is signed with both kinds of signature, and backups encrypted to public keys use post-quantum age keys. Passphrases are not affected"],
                ["Stored credentials, passwords and tokens", "Not affected: the encryption and hashing they use are not what quantum computers break"],
            ]),
            P("SSL certificates and sign-in through outside identity providers still use classic signatures, as everywhere: they change when certificate authorities and providers do. A recording made today doesn't help anyone against those."),
            H("Your reverse proxy"),
            P("The proxy in front of Agile Planner ends the SSL/TLS connection, so it decides. These use the hybrid key exchange by default with every client that offers it, and a classic one with the rest:"),
            TABLE(["Software", "From version"], [
                ["Caddy", "2.10"],
                ["nginx", "Any that is built with OpenSSL 3.5 or later (`nginx -V` shows it)"],
                ["Chrome, Edge", "131"],
                ["Firefox", "132 (Android: 145)"],
                ["Safari", "26 (iOS 26, macOS 26)"],
                ["Tools using OpenSSL, such as most builds of `curl`", "OpenSSL 3.5"],
                ["Java", "27"],
            ]),
            P("Older clients keep working over a normal, secure connection. For most installations there is nothing more to do. The cost is about 0.2 milliseconds for each new connection."),
            H("Accept only post-quantum connections"),
            P("Where you control every browser and tool that uses Agile Planner, you can have the proxy refuse every other connection."),
            WARN("In strict mode a client without the hybrid key exchange can't connect at all. It sees a failed connection, not a page that explains it."),
            P("Look first at what your clients use. In nginx, add a second log to the server block and read it after a week; every line that doesn't say `X25519MLKEM768` is a client that would be locked out:"),
            CODE("""log_format tls '$remote_addr $ssl_protocol $ssl_curve "$http_user_agent"';   # in http { … }
access_log /var/log/nginx/tls.log tls;                                      # in server { … }"""),
            P("Caddy's access log doesn't name the key exchange: set strict mode up on a second host name first and try your clients there."),
            P("Check these before you switch:"),
            UL([
                "Browsers older than the versions above, and company proxies or security software that open SSL/TLS connections.",
                "Your own scripts, monitoring, and other Vectored products linked to this one.",
                "Webhooks from GitHub and calls from Microsoft Teams. Neither company says whether its calls offer the hybrid key exchange, so test yours before you rely on it.",
                "Your scripts that use the [REST API](rest-api.html).",
            ]),
            P("Then set it for the public address only. Traffic between the proxy and Agile Planner stays as it is."),
            CODE("""# Caddy, in the site block
tls {
    protocols tls1.3
    curves x25519mlkem768
}

# nginx, in every server block on the same address and port
ssl_protocols TLSv1.3;
ssl_ecdh_curve X25519MLKEM768;"""),
            P("On Kubernetes, set it at the ingress controller. Traefik takes a `TLSOption`, named on the ingress with the annotation `traefik.ingress.kubernetes.io/router.tls.options`:"),
            CODE("""apiVersion: traefik.io/v1alpha1
kind: TLSOption
metadata: { name: post-quantum-only }
spec:
  minVersion: VersionTLS13
  curvePreferences: [X25519MLKEM768]"""),
            P("To check it, connect once with each key exchange (OpenSSL 3.5 or later). The first must connect and the second must fail:"),
            CODE("openssl s_client -connect planner.example.com:443 -groups X25519MLKEM768 </dev/null\nopenssl s_client -connect planner.example.com:443 -groups X25519 </dev/null"),
        ])),
]
