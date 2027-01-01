# MeshMapper Privacy Policy

**Last updated 22 December 2026**

This policy covers the MeshMapper mobile app, including the 1.5 beta, our websites, regional maps and My MeshMapper portal. You can use a verified copy of the app without a portal account.

**Online drives send precise locations and radio observations to MeshMapper.** The public map shows coverage. Administrators can see detailed observations. Offline recordings stay on your phone until you choose to upload or export them. [View your choices](#your-rights) or contact [admin@meshmapper.net](mailto:admin@meshmapper.net).

## Information We Collect

### Account Information

When you sign in or link your account through Discord, what we receive depends on where you sign in.

- When you use **My MeshMapper**, you can give us permission to receive your Discord user ID, username, avatar and email address. Your Discord avatar reference is stored with your account, but it is only shown on your public leaderboard profile if you turn that option on.
- For **region administration and the main site**, we receive only your Discord user ID and username.

We use your Discord user ID to send you automated notifications, such as direct messages about your regions or pending repeaters.

If you create a **My MeshMapper** portal account, we store your chosen username, your display name, your email address (used for account verification and password resets), a hash of your password, and when the account was created and last signed in. Your email address is never displayed publicly and is not used for marketing.

If you contact us through the region onboarding form or the contact form on the website, we receive the email address and message you provide. Master and Global administrators share the support inbox for general requests. Send privacy and account deletion requests directly to [admin@meshmapper.net](mailto:admin@meshmapper.net).

### Location and Coverage Data

With location permission, the app uses your position to show you on the map. Even when you are signed out or have no mapping mode running, it can send your position to MeshMapper to check the region and keep a connected radio signed in. For these checks, the server keeps the region and discards the location. While a radio is connected, location use can continue with the screen off or another app open. Disconnect the radio and leave the app to stop background location use.

When you map online or upload an offline session, we receive the following information.

- **GPS coordinates** (latitude and longitude) of your device during active sessions
- **Signal metrics** such as RSSI, SNR, and hop counts
- **Session metadata** including timestamps, region, and session identifiers
- **Node identifiers** for mesh network repeaters and devices encountered, including your device name
- **Device identity**, including your companion radio’s public key, a persistent identifier for that mesh node
- **Device and radio details**, such as your radio model, app version, radio frequency, transmit power, external-antenna setting, GPS accuracy, altitude, and noise-floor readings

We use these reports to build community radio coverage maps.

MeshMapper also records publicly broadcast mesh adverts (node name, public key, and time last heard) received by observers, including from people who do not use MeshMapper.

The app can also upload signed repeater adverts received during mapping, including ones in saved sessions. Reports include the receiving phone's coordinates for regional routing and the radio preset. We count distinct contributors without publishing their names or phone positions with the advert reports.

**On the radio**, mapping pings normally carry a short tag so we can match a ping to observations from the mesh. **Broadcast My Coordinates** is off by default. If you enable it, people within radio range may receive your coordinates. The radio's own adverts can reveal its name, public key and position independently of this setting.

### Technical Data

We also process technical and support information.

- IP addresses and browser user-agents, used for rate limiting and abuse prevention. Full IP addresses are recorded in server access logs kept for about 30 days. For signed-in app sessions, we also store the IP address and user-agent last used with each app login token until that token expires (at most one year).
- To block unauthorized scraping on meshmapper.net and the packet analyzer (analyzer.meshmapper.net), we keep the IP address, user-agent, country and requested paths of clients flagged as automated traffic, for up to 180 days after the address was last seen. For addresses flagged in the last 7 days, banned in the last 30 days or linked to an attempt to get around the block, we also keep their other requests for 14 days, and the evidence for that attempt for up to 180 days. For two days we also keep only the address and time of every request we let through, so shared addresses are not banned by mistake. Reports that include these IP addresses are posted to Discord for the MeshMapper team and stay there. The same records, retention and reports apply on both sites. Anyone can use the MeshMapper Discord bot's `!amibanned` command on any IP address. The bot answers in the channel whether it is flagged on each site, or banned until when and for what short reason. MeshMapper staff can see more detail in private.
- Privacy-first, cookieless website statistics run on our own servers. Your country is looked up from your IP address using a local database, and the IP address is not stored for statistics.
- If you ask the MeshMapper Discord bot a question, your Discord username, the channel, your question and the bot's answer are logged (the most recent 1,000 interactions).
- When file logging is on, the app keeps up to ten rotating debug logs on your phone. Logs may include precise locations, times, app version, phone model, operating system and radio identifiers. If you choose to share logs, MeshMapper receives the selected files and upload details including your companion name and public key when available.
- When you submit feedback, the title, description and optional username are sent to GitHub and may be public. Check the suggested name before sending. Leave out private details, passwords, keys and access tokens. Sharing logs is a separate choice.

### App Verification

Starting with version 1.5, the app checks whether this copy of MeshMapper can upload. This helps us prevent abuse, investigate disputed observations and avoid awarding credit twice. Check **Settings → Installation Status** even if you have never signed in. Supported older apps can continue to use their existing App key during the beta.

- **Signing and verification.** The app creates a signing key on your phone. Its private part stays there. MeshMapper stores the public key, installation identifier, key history and verification results. These identify the installation. They cannot tell us who carried the phone.
- **iPhone.** Apple certifies the app installation through App Attest. We record available app, build and release information. Some devices do not supply a signed release category.
- **Android.** We check the app's signature and build, system and boot state, and available security patch dates. Our servers download public trust lists from Google and GrapheneOS. Those downloads contain no installation details. If Android runs out of verification keys twice and you request personal uploads, the app includes the key error, retry advice and any available boot and bootloader lock status reported by your phone. Master Administrators can see this private report for up to 90 days. It does not determine approval.
- **Personal uploads.** If offered, you can authorize an installation through My MeshMapper. We record the portal account, consent and approval decision. Requests may be approved automatically or reviewed by an administrator. Signing in to manage a radio during a platform-verified drive does not attach your portal account to that drive.
- **Investigations.** We privately link a signed drive to the uploading installation and any personal approval used. For a saved drive, we also record the original recording installation when verifiable, or flag older recordings and those made before enrollment. Only current Master Administrators can look up these links to review submissions and decide on upload access. They do not appear on maps or leaderboards.

If your installation is blocked, you can still record offline. Choose **Request review by email** where offered, or email [support@meshmapper.net](mailto:support@meshmapper.net). The app opens a draft without adding installation identifiers or logs. You decide what to send.

## How We Use Your Information

We use your data to build coverage maps and leaderboards, credit contributions, manage drives, respond to support requests, improve map accuracy and prevent abuse. We monitor service errors, limit excessive requests and check whether an installation can upload.

## Data Sharing and Visibility

- **Public coverage.** The public map groups observations into coverage cells. It does not show the individual phone fixes or the private installation link. Someone who knows when and where you mapped may still infer your movements.
- **Administrator access.** Regional administrators can examine precise locations and radio details for coverage in their regions. Global administrators can review these across regions.
- **Public credit.** Coverage and points follow the companion radio. A linked leaderboard profile can connect contributions to a public display name. Anonymous Mode hides the companion name and excludes you from the public leaderboard. MeshMapper can still associate the session with the radio’s public key.
- **We do not sell your personal data** to third parties.
- **We do not share your data with advertisers.**
- **Optional third-party forwarding.** If you enable **Custom API Endpoint**, the app also sends uploaded pings, including locations and radio information, to the address you choose. This includes saved drives you upload later. The recipient controls its own copies. This option is off by default.

## Data Storage and Security

- The app connects to radios over Bluetooth, Wi-Fi or USB. After upload, the saved session can stay on your phone until you delete it. An exported copy is stored wherever you save it.
- Before downloading an offline map, the app checks available storage on your phone. If space is low, it shows how much is available and stops the download.
- If you use the Apple Watch companion, the iPhone can send the watch your location, nearby repeaters, observations and drive status. The watch stores display and mapping preferences locally and uses Apple Maps for its base map.
- The portal uses server sessions. Version 1.5 signs protected requests and uses short-lived permissions. A failed check does not switch the app to a shared key.
- Data sent from the wardriving app to our servers is transmitted over secure (HTTPS/TLS) connections, and our MQTT data ingestion also runs over TLS.
- Wardriving-channel messages carried over the mesh use the MeshCore channel's standard AES encryption and are decrypted on our ingestion server. This relies on the shared public channel key, and some mesh traffic (such as repeater advertisements and status pings) is transmitted unencrypted as part of the mesh protocol. Treat the mesh channel as public.
- We take reasonable measures to protect your data, but no method of electronic transmission or storage is 100% secure.

## Third-Party Services

Map and search providers can receive your IP address and requests for the area or place you look up. Other services help us verify installations, deliver mail and handle support requests.

- **Apple** for App Attest on iPhone and maps on Apple Watch ([Apple Privacy Policy](https://www.apple.com/legal/privacy/))
- **Discord** for OAuth authentication ([Discord Privacy Policy](https://discord.com/privacy))
- **MapLibre GL** as the map rendering engine ([MapLibre](https://maplibre.org/))
- **OpenFreeMap** for standard, bright, and dark base map tiles ([OpenFreeMap](https://openfreemap.org/))
- **OpenTopoMap** for topography tiles ([OpenTopoMap](https://opentopomap.org/))
- **Esri** for satellite imagery. Sources include Esri, i-cubed, USDA, USGS, AEX, GeoEye, Getmapping, Aerogrid, IGN, IGP, UPR-GP, and the GIS User Community ([Esri Privacy Policy](https://www.esri.com/en-us/privacy/overview))
- **Google Maps** for the Google Satellite and Google Hybrid base layers ([Google Privacy Policy](https://policies.google.com/privacy))
- **AWS Open Data Terrain Tiles** for 3D terrain elevation data
- **Nominatim** for geocoding / location search ([Nominatim Usage Policy](https://operations.osmfoundation.org/policies/nominatim/))
- **OpenStreetMap** for map data ([OpenStreetMap Privacy Policy](https://wiki.osmfoundation.org/wiki/Privacy_Policy))
- **MeshMapper MQTT broker**. Observer data is ingested through MeshMapper's own MQTT broker over TLS. We also collect observer data published to the public LetsMesh.net broker, which is not MeshMapper infrastructure and is run under its operator's own terms ([LetsMesh](https://letsmesh.net/))
- **Discord CDN** for loading public leaderboard avatars
- **Email delivery**. Account, invite and notification emails are sent through an email relay service
- **GitHub** for handling in-app bug reports, which may include information you choose to submit in a report ([GitHub Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement))
- **OpenTopoData** for elevation lookups ([OpenTopoData](https://www.opentopodata.org/))
- **Content delivery networks**. Our web interface loads fonts, scripts, and an anti-abuse CAPTCHA widget from third-party CDNs (including Google Fonts, unpkg, jsDelivr, Cloudflare cdnjs, and cap.js). These providers may receive your IP address and browser user-agent when their assets are loaded.

## Data Retention

- Unless removed, coverage and session data is retained indefinitely to maintain historical map accuracy. Regions may remove pings whose repeaters have moved or disappeared.
- Repeaters not heard for 30 days are marked inactive. Records of other mesh devices heard on the air (node name, public key and when they were last heard) are kept, and some repeater metadata expires after 90–180 days.
- Mesh adverts are public radio broadcasts. We keep them as network records. A radio that keeps advertising can appear again. Separate controls apply to your contributed pings and account.
- We keep account information while you use the account. You can [delete your account](#delete-your-account) at any time. Deleted data may remain in routine backups until they are overwritten. Restoring a backup does not restart the time limits on private drive links.

### Verification and support records

**Private drive links expire 90 days after the drive ends**, measured in UTC. At that point, administrators can no longer look up the drive by installation or the installation by drive, even if deletion is running late. Deleting the whole drive removes its link sooner. Signing in, retrying, replacing a key or restoring access never extends this deadline.

- **Online drives** end when you finish the session. A silent session expires after five minutes. If it does not recover within 30 minutes of the last activity, we count from that five-minute expiry.
- **Saved drives** have no server deadline while kept only on your phone. The clock starts when the server accepts the last part or when an unfinished upload session closes or expires. A later session has its own deadline for new contributions.

Map observations, credit and decisions about upload access remain after the private link expires.

| Record | How long we keep it and why |
| --- | --- |
| Temporary permissions | Verification challenges last two minutes. Consent requests last ten minutes and approved codes last five minutes. Upload permissions last up to one hour and read permissions last five minutes. We may check expired permissions for five more minutes to tell the app to renew. Cleanup removes expired records in batches. |
| Upload receipts | Recording references, digital fingerprints, upload progress, tag allocations and results can remain without a scheduled expiry to prevent duplicate credit. Interrupted deliveries may retain observations and routing information until delivered or resolved. A receipt cannot authorize another upload. |
| Credentials and decisions | We keep public keys, key history, verification and release details, approvals, blocks, restorations and decision history without a scheduled expiry. This lets us verify old recordings, enforce blocks and review decisions. The decision history records the administrator, time and reason and omits routes and drive identifiers. |
| Verification statistics | We keep daily counts for 90 UTC days, then delete them in batches. They group results by platform, release channel and patch age without locations or installation identifiers. |
| Optional debug uploads | Upload permission lasts 15 minutes. By default, cleanup removes incomplete uploads after one day and uploaded files after 90 days. A separate receipt has no scheduled expiry to prevent duplicate tickets. GitHub issues and support correspondence can remain after log deletion. |

## Your Rights

- **Change what you share.** Use your phone settings to withdraw location or Bluetooth permission. This can prevent mapping or connecting a radio. In **Settings → Wardriving**, review Anonymous Mode and Broadcast My Coordinates. Disable any custom forwarding you no longer want.
- **Manage saved files.** In **Settings → Data → Offline Sessions**, export or delete local recordings. Deleting a local copy does not remove an upload. In **Settings → About & Support**, review debug logging.
- **Manage contributions.** After verifying ownership of your radio in [My MeshMapper](portal.md), you can view sessions and delete some or all of your contributed pings and the associated leaderboard credit. In the portal's **Connected apps** settings, you can revoke personal upload permission for an installation.
- **Request help with data removal.** Email [admin@meshmapper.net](mailto:admin@meshmapper.net) about remaining session records, support reports or data you cannot remove yourself. We may ask you to verify ownership. Never send a password or private key.

Depending on where you live, you may also have rights to access or correct your information, object to processing or ask us to restrict it. Use the same email address to make a request.

### Delete your account

In the app, open **Settings → MeshMapper Account → Delete account** while signed in. You can also use the [account deletion page](https://portal.meshmapper.net/delete-account/) without the app. Verify your password or use the Discord account already linked to your profile. Review the username and choose whether to remove coverage before confirming. You can cancel at this point. Administrators must transfer their roles first.

**Deletion is immediate and permanent once confirmed successfully.** We remove your profile, email address, password hash, Discord link and leaderboard identity. We release your companion and repeater claims, invalidate portal and app logins, delete your personal API key and withdraw personal upload approvals. Other owners keep their claims. Cached leaderboard entries may take up to 24 hours to refresh.

**Coverage stays on the map by default.** Historical pings and credit remain associated with the radio public key. Someone who proves ownership of that radio later may see its history. To remove those pings and credit across regions, select **Also delete my contributed coverage data**. This applies to every radio currently linked to your account, including contributions by other people using those radios. It does not remove public radio adverts, separate session records, saved files on your phone or exported copies.

A verified installation can still map without an account. Deletion does not lift an installation block or clear a review hold. We retain the [verification and support records](#verification-and-support-records) described above, including internal account references in approval and security history, to enforce restrictions and prevent duplicate credit. Existing backup copies expire when overwritten.

## Children's Privacy

MeshMapper is not directed at children. We do not knowingly collect personal information from children. If you believe a child has provided us with personal data, please contact us at admin@meshmapper.net so we can remove it.

## Changes to This Policy

We update the date at the top of this page when this policy changes.

## Contact

If you have questions about this policy, please reach out via the MeshMapper Discord community or contact us at admin@meshmapper.net.
