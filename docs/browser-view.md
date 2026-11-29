# Independent browser viewer

Viewer source, authentication/TLS, static assets, tests and deployment now live
in [yi-view](https://github.com/amberdemon/yi-view). The repository may require
access to the owner's private GitHub account. The bridge no longer launches a
browser server or owns viewer passwords/certificates.

The viewer uses this bridge's authenticated `GET /api/v1/cameras` and go2rtc's
private `/api/stream.mp4?src=yi_<first-12-stable-id>` publisher. The viewer filters
camera metadata and keeps the bridge token server-side. This is the existing
protocol; camera account credentials remain exclusively in the bridge.

For Docker, connect the bridge to the private user-defined network
`yi-view-private` with alias `yi-bridge`. Its API (8099) and go2rtc (1984) need
no LAN-published ports. Keep any development API/RTSP host mappings on loopback.
Set `YI_GO2RTC_API_BIND=0.0.0.0` on the bridge for this private-network
connection. The default remains loopback; bridge control/ingest always uses
loopback. Do not publish port 1984 to the host. Only yi-view publishes HTTPS
on the home-network address.

## Migration from the embedded viewer

1. Build the bridge without viewer code and the separate yi-view image.
2. Stop the original bridge container, retaining it for rollback. Never run two
   relays against the same bridge data simultaneously.
3. Copy only the old `/data/viewer` directory into a separate viewer volume at
   `/data/viewer`, retaining file permissions. This preserves the viewer password
   hash, sessions and private CA, so the same browser address and trust work.
4. Supply `/data/backend-api-token` to yi-view through a read-only secret file;
   do not mount all bridge data into the viewer. Do not put the token in an env
   var, command argument, browser asset or repository.
5. Recreate the bridge with its existing private vendor mount and data volume,
   without port 8097. Start yi-view on the previous HTTPS host/port.
6. Check login, both streams, certificate fingerprint, API isolation and restart
   recovery. See the yi-view documentation for setup and verification.

Retain `/data/viewer` in the old bridge volume as a rollback snapshot. The new
viewer uses separate data; future password/session changes are not mirrored to
the snapshot. To roll back later, stop yi-view and the new bridge, copy the latest
viewer directory back if needed, then restore the old container and its original
port bindings. Never run both viewer auth stores concurrently on one data set.

The earlier browser verification JSON records historical acceptance before the
extraction. It remains as evidence; it is not a claim that this bridge includes
the viewer today.
