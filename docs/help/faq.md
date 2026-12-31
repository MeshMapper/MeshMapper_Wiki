# Frequently Asked Questions

---

## General

??? question "What is MeshMapper?"
    MeshMapper is a community-driven, web-based RF coverage mapping platform for MeshCore LoRa mesh networks. Users "wardrive" with mobile devices to collect GPS-tagged signal data, which is then visualized on interactive maps showing coverage areas, dead zones, and repeater locations.

??? question "How much does MeshMapper cost?"
    MeshMapper is completely free to use. The platform is community-driven and maintained by volunteers.

??? question "How do I contact MeshMapper support?"
    Email [support@meshmapper.net](mailto:support@meshmapper.net) or open **About → Contact Us** on the map. Master and Global administrators share the support inbox. For private account or privacy requests, email [admin@meshmapper.net](mailto:admin@meshmapper.net). Never include passwords, sign-in links or private keys.

??? question "How do I get my region added to MeshMapper?"
    Use the [new region form](../regions/onboarding.md). You need a valid email address and at least one observer sending data to the MeshMapper MQTT broker (see [MQTT setup](../observers/index.md)). Linking Discord is optional.

??? question "How do I set up an observer?"
    Choose a method in the [MQTT observer setup guide](../observers/index.md), then configure it to send reports for your region to the MeshMapper broker. Check **Region → Observers** on your region's map after the first report arrives.

??? question "What is a region?"
    A region is a geographic area on MeshMapper that has its own map, administrators, and settings. Regions are typically centered around a city or metropolitan area. Some regions are grouped into multi-region setups that share a single map view.

??? question "My repeater shows as Ambiguous. Why?"
    As a region's mesh network grows, two repeaters can end up sharing the same short ID. When MeshMapper can't tell a repeater apart from another at the ID width it advertises, it marks it **Ambiguous** and doesn't credit pings to it. See [Duplicate Repeater IDs](../map/duplicate-repeater-ids.md).

??? question "Why isn't my repeater showing on the map?"
    Its advert must be heard by a connected observer, and the repeater needs location coordinates. Check **Region → Observers** and whether your region requires approval for new repeaters. Follow the [repeater troubleshooting steps](troubleshooting.md#repeater-not-showing) if it still does not appear.

??? question "Does MeshMapper support multibyte?"
    Yes, MeshMapper fully supports multibyte repeater hops/paths. See [Multi-Byte Repeaters](../map/multi-byte-repeaters.md).

??? question "How long does it take for my region to be onboarded?"
    Once the onboarding form is completed, the MeshMapper servers perform an MQTT verification.  This checks that an observer in the region is sending data to the MeshMapper MQTT broker (we also accept data seen on the public LetsMesh broker, which isn't MeshMapper infrastructure). This can take up to 5 minutes. If verification is successful, the region is presented to the MeshMapper administration team for review. The team checks that boundaries are set correctly, reads any notes added during onboarding, determine if the region should belong to a multiregion, etc.  Once complete, the region is deployed.  As the process after MQTT verification is manual, the time to complete can vary, but typically regions are onboarded in under 24 hours.

---

## Wardriving & Coverage

??? question "What is wardriving?"
    Wardriving is the process of traveling through an area while collecting signal data from your mesh network. As you move, the MeshMapper companion app records GPS coordinates alongside signal quality data, building a picture of where your network has coverage.

??? question "Why can I use Discovery and Trace but not Active or Hybrid?"
    Discovery was called **Passive** in versions before 1.5.0. It sends zero-hop requests to nearby repeaters and records traffic your radio hears. Discovery and Trace work without a TX slot, even offline.

    Send Ping, Active and Hybrid share one TX slot assigned when you connect. Check **Settings → Wardriving → Modes → Flood Traffic**. If the region has disabled it, ask your admin. If all slots were taken when you connected, reconnect when one is free. See [Wardriving Modes](../app/wardriving-modes.md#tx-capacity-limits).

??? question "What do the different coverage colours mean?"
    Each colour represents a different type of signal interaction:

    - **Green (BIDIR)** — Two-way confirmed link
    - **Orange (TX)** — Transmitted and routed through the mesh, but no repeats heard back
    - **Purple (RX)** — Heard mesh traffic, but didn't transmit
    - **Cyan (DISC/TRACE)** — A discovery or trace request got a reply
    - **Grey (DEAD)** — A repeater heard it, but no other radio received the repeat
    - **Red (DROP)** — No repeats heard and no successful route

    For more detail, see [Understanding Visuals](../map/visuals.md).

??? question "Do I need the companion app to contribute data?"
    Yes. The MeshMapper companion app is the primary way to submit wardriving data. It is available for both Android and iOS. See [Getting Started](../app/getting-started.md) for setup instructions.

??? question "Does the wardriving app broadcast my location on the mesh?"
    Not by default. TX pings sent on the #wardriving channel carry a short anonymous token instead of coordinates, and your GPS position travels only to the MeshMapper server over the internet. Anyone listening on the channel sees the token, not where you are. If you *want* your live position visible on the air (e.g., so local mesh users can follow your drive), enable **Broadcast My Coordinates** under Settings > Wardriving in the app.

??? question "Can I view or delete the data I have contributed?"
    Yes. Create an account on the [My MeshMapper portal](../community/portal.md), link your companion device (a quick cryptographic proof over USB or Bluetooth), and you can view your sessions, see your own pings on the map, set your leaderboard display name, and delete some or all of your contributed pings. To delete your account, follow the [account deletion steps](../privacy.md#delete-your-account).

??? question "Why isn't my recent data showing on the leaderboard?"
    Leaderboards and profile statistics are regenerated about once a day, so new contributions can take up to 24 hours to appear. The coverage map itself updates in near-real-time.

??? question "Why does the app show Deferred instead of sending a ping?"
    Smart Pinging is holding that ping because the square you are in already has recent coverage on the map. By default (**Delay only flood pings** on) only flood pings are held, and only in green squares; discovery requests always go out. The ping is kept, not dropped: it goes out the moment you reach a square with nothing recent, and you are credited for the square you crossed without transmitting. It is on by default. See [Smart Pinging](../app/wardriving-modes.md#smart-pinging), or turn it off under Settings > Wardriving in the app. To hold discovery requests too, turn **Delay only flood pings** off; with it on, discovery keeps going out and only flood pings wait in green squares.

??? question "In Hybrid mode with Smart Pinging, which ping goes out when I reach a clear square?"
    Usually the GRP_TXT. Smart Pinging holds only one ping at a time, and Hybrid alternates between the flood GRP_TXT on #wardriving (the TX channel message) and the zero-hop discovery request. Once a GRP_TXT has been held, a discovery request deferred after it never takes its place, so the GRP_TXT is the first ping into the clear square and can paint it green. A discovery request goes out first only if you reach a clear square before any GRP_TXT was held, for example right after starting Hybrid on already covered ground. Hybrid then carries on with the other kind. See [Smart Pinging](../app/wardriving-modes.md#smart-pinging).

??? question "Do I lose leaderboard points when Smart Pinging holds a ping?"
    No. Each square where a ping was held is reported to MeshMapper (a held discovery only earns credit with Delay only flood pings turned off), checked against the region's own coverage data, and credited at 1.5 points once verified. Verified squares also count toward the Airtime Saver, Airtime God and Airtime Legend awards and the Top Airtime Savers board. Like the rest of the leaderboard, the credit appears after the next daily update.

??? question "Do coverage tiles expire when a repeater moves or disappears?"
    Coverage remains until its underlying pings are removed or filtered out. An admin can enable [stale ping cleanup](../regions/admin-panel.md#stale-ping-cleanup-auto-delete-orphaned-pings) for pings whose repeater moved or vanished, or preview and confirm a one-time purge. A time filter can hide older tiles without deleting their data.

---

## Mobile App

??? question "Where can I download the MeshMapper app?"
    The companion app is available on both the Google Play Store (Android) and the Apple App Store (iOS). Search for "MeshMapper" or visit the [Wardriving App](../app/index.md) page for direct links.

??? question "How does the app connect to my MeshCore device?"
    The app connects to your MeshCore device over Bluetooth, over TCP/Wi-Fi, or over USB on Android. See the [Connection Guide](../app/connection-guide.md) for pairing instructions and troubleshooting tips.

??? question "How do I join the app beta?"
    In the MeshMapper Discord server, open **Channels & Roles** and select **Yes** for beta testing. Then use [TestFlight for iOS](https://testflight.apple.com/join/PXxfr5Jr) or the [GitHub APK for Android](https://github.com/MeshMapper/MeshMapper_Project/releases/). Android users can also [add MeshMapper to Obtainium](https://apps.obtainium.imranr.dev/redirect?r=obtainium://app/%7B%22id%22%3A%22net.meshmapper.app%22%2C%22url%22%3A%22https%3A%2F%2Fgithub.com%2FMeshMapper%2FMeshMapper_Project%22%2C%22author%22%3A%22MeshMapper%22%2C%22name%22%3A%22MeshMapper%22%2C%22preferredApkIndex%22%3A0%2C%22additionalSettings%22%3A%22%7B%5C%22includePrereleases%5C%22%3Atrue%2C%5C%22fallbackToOlderReleases%5C%22%3Atrue%7D%22%2C%22overrideSource%22%3A%22GitHub%22%7D) to follow prereleases.

??? question "How do I claim a repeater I administer?"
    Sign in to your MeshMapper account in the app, connect your companion, select the repeater on the map, then tap **Manage**. Sign in with the repeater's admin password and tap **Claim**. The claim lists your account as a repeater administrator on the map.

??? question "Why does the app say my companion is unknown?"
    The server has not recognized that radio's public key yet. Use the official MeshCore app to advertise the companion on the mesh, wait for an observer to receive it, then reconnect to MeshMapper. Check that you are in an active region with an observer.

??? question "Does MeshMapper work with CarPlay or Android Auto?"
    The iOS Live Activity can appear as a small CarPlay dashboard card on supported iOS versions. There is no full CarPlay map or Android Auto screen in the app. Android audio is designed to duck and release car audio during app sounds.

??? question "What happens when I drive across a region boundary?"
    The app pauses if it is outside every active region. When it enters another region, the server can transfer the active session to that region and the app resumes after zone authentication. A multiregion group provides a shared map for neighboring regions. Keep GPS accurate and watch the zone indicator on a long drive.

??? question "Can I wardrive from an airplane?"
    No. The app blocks or ends wardriving when GPS indicates aircraft travel. The server also flags suspiciously fast uploaded sessions for administrator review. Map an area from the ground instead.

---

## Administration

/// details | How do I become a region administrator?
    type: question
    attrs: {id: become-region-admin}

For a new region, volunteer in the [onboarding form](../regions/onboarding.md#volunteer-as-region-administrator). After approval, you'll receive an invite to set up your admin account. For an existing region, ask its administrator for an invite. If the region has no administrator or that person is unresponsive, ask a Global Admin in the MeshMapper Discord for help with access.
///

??? question "How do I change my region boundary?"
    Open your region's admin panel and go to **Settings → Region Boundary**. Follow [Defining a Region's Boundary](../regions/boundaries.md) to load, draw or import your outline, then save your settings. If the panel refuses the save for [overlap](../regions/boundaries.md#if-a-boundary-overlaps-another-region), the message names the neighbouring region you need to check.

/// details | Another region's boundary overlaps mine. What do I do?
    type: question
    attrs: {id: boundary-overlap}

[Contact the other region's admins](region-admins.md) and agree on a shared border. For example, decide which counties each region will cover and use the same county lines on both maps.

**The region giving up territory saves first.** Once that change is visible, the other admin can extend their boundary to meet it. If you can't reach the other admin or agree on a border, tag a Global Admin in the MeshMapper Discord with both region codes. Global Admins can edit either region.
///

??? question "How do I request a multiregion group?"
    Ask a Global Admin in the MeshMapper Discord to create the group or add your region to one. Each region keeps its own data. See [Multiregion Groups](../regions/multiregions.md#requesting-a-multiregion-group).

??? question "Where can I find my region's administrator?"
    Open **Region Info** on your region's map. See [Finding Your Region's Administrators](region-admins.md) for other ways to reach them.

??? question "I'm an admin. Where do I manage my region?"
    Region administrators can manage settings, repeaters, and sessions through the admin panel. See [Admin Panel](../regions/admin-panel.md) for details.

### Region setup and access

??? question "How do I rename my region?"
    In your region's admin panel, open **Settings → Public Display**, change **Region Name** and click **Save All Settings**. Only the name people see changes: your region code, web address and data stay the same. The country at the end of the name (", CA") can't be changed there; ask a global administrator for that or for a new region code. In a multiregion group, the group admin can rename the group and each member region from the group's Settings tab. See [Public Display](../regions/admin-panel.md#public-display).

??? question "What if my region's administrator is inactive?"
    Contact a Global Admin through the [administrator contact guide](region-admins.md). A global administrator can grant region access to another verified MeshMapper account, so an inactive administrator does not have to issue the invite.

??? question "How do I split or merge regions?"
    Coordinate the new boundaries with neighboring admins, then ask a global administrator. The global panel can merge whole regions, including their sessions, or move pings within a selected area. An area transfer does not move whole sessions. Changing a boundary alone does not move earlier data.

??? question "How big should my region be?"
    Size it by practical driving access; major hubs can cover a larger area where that makes sense. Drop the pin on your area and use **Load Boundary**, following county lines where possible, and avoid gaps and overlaps with neighboring regions. Coordinate it with them. Custom drawn or GeoJSON boundaries are for special cases only. The onboarding form checks for substantial overlap, and the MeshMapper team reviews each request. See [Region Guidelines](../regions/onboarding.md#region-guidelines) and [Boundary](../regions/onboarding.md#3-boundary).

??? question "Can I use any three letters as my region code?"
    No. Pick the IATA code of a recognizable airport with scheduled commercial passenger service near your area. An airport alone isn't a reason for a separate region. The form checks that the code is available and geographically appropriate; it will suggest nearby codes when one is too far away. See [Code](../regions/onboarding.md#1-code).

??? question "Why does the form say my code is already used or pending?"
    A code can belong to only one active or pending region. Open that region's subdomain to check its pending status, and contact a Global Admin if the request appears stuck. Do not submit another region with a made-up code.

??? question "Why did my onboarding submission fail?"
    Read the error shown by the form. It checks the airport code, region name, email, boundary and overlap with existing regions. Correct the reported field and retry; if the form says you have submitted too often, wait a few minutes.

??? question "Does my area already have a region?"
    Check the [MeshMapper region map](https://meshmapper.net) before starting a request. If a nearby region can reasonably expand to include your area, contact its administrator first. The new-region form checks for overlap with existing boundaries.

??? question "My observer is online. Why is onboarding still pending?"
    The pending request must receive observer reports tagged for its region code through a supported MQTT broker. A connected observer that has sent no matching reports does not complete verification. Check the pending status page and [observer setup](../observers/index.md), then wait for manual approval once verification passes.

??? question "Which code should an observer use? Can a region have aliases?"
    Set the observer's IATA topic to the region code shown in MeshMapper. Each region has one code; a multiregion group joins separate coded regions for a shared map. If you need the code changed, ask a global administrator instead of publishing under an unrelated code.

??? question "How do I get a Discord region-admin role?"
    Admin panel access and the Discord role are separate. The bot assigns the role when a Global Admin grants access through the bot, but an email invite may not update Discord. If your admin access works and the role is missing, ask a Global Admin to check it.

??? question "Why has my admin invite not arrived?"
    Check the email address used by the inviting admin and your spam folder. The inviter can resend or revoke a pending email invite from the admin panel. Bot-issued invites go by Discord DM, so allow DMs from the server if that route was used.

??? question "Why am I no longer listed as an admin?"
    Sign in with the MeshMapper account that received the invite and check that it was accepted. If the region is absent from that account, ask a global administrator to check its current region access. The admin panel checks current permissions when you open it.

??? question "How do admins work in a multiregion group?"
    A group administrator can work across the group's member regions; a member-region administrator keeps access to that region. Ask a global administrator to grant the group or additional region to the right verified account. See [Multiregion Administration](../regions/multiregions.md#administration).

??? question "What if my admin login stopped working after an account change?"
    Use the portal's [**Forgot password** flow](../community/portal.md#reset-your-password) or [**Sign in with Discord**](../community/portal.md#sign-in-with-discord) for the account you linked. If login succeeds but your region is missing, ask a global administrator to check its access grant. The bot cannot reset an admin password.

??? question "Is a separate portal account needed for each region?"
    No. One verified MeshMapper account can hold access to several regions. The same login works on the portal and on each admin panel you are allowed to use.

??? question "Why do my region's wardriving settings revert?"
    If your region belongs to a multiregion group, its radio presets are controlled by the group and copied to member regions. Change them in the group admin panel, or ask a group administrator. For a standalone region, save the preset in its own **Settings** tab and check for any save error.

??? question "What does the traffic scope setting do?"
    **Wardriving Scope** is the scope the app sends its own pings in. **Scopes to Monitor** controls which scopes the map looks for in heard traffic. The wardriving scope and scopes reported by local repeaters are included automatically; add other scopes only when you need to track them.

??? question "Can my region keep wardriving traffic within its own scope?"
    Set the **Wardriving Scope** in the region or group admin settings for the radio preset your app uses. This chooses the scope of the app's outgoing pings; **Scopes to Monitor** only affects what the map tracks and does not constrain those pings.

??? question "Why does my region map open in the wrong place?"
    A single-region map starts at the region's stored centre; a group map starts around its members. Your browser may also remember a zoom level. A region admin can adjust the boundary editor's centre pin; ask a global administrator if the region's stored centre or name needs correction.

??? question "Where do I edit my region description, contact details or channels?"
    Open your region's admin panel and use **Settings** for the region name, message, links and public channels. Your own contact details are under **User Settings**.

??? question "How do I group several companions under one contributor?"
    Link your own devices to one [portal account](../community/portal.md#linking-your-companion-devices). They then appear together as one entry on the leaderboards.

??? question "Can duplicate leaderboard entries or old device data be merged?"
    Link the devices you still control to one portal account. If the old device cannot be linked, ask a Global Admin on Discord for help. Do not delete an account or device record to try to merge history.

### Portal accounts

??? question "Where do I link Discord, and is it required?"
    Sign in to the [portal](../community/portal.md), open your account settings, and choose **Connect Discord**. It is optional for an ordinary account. A Discord-bound admin invite must be accepted while signed in with the invited Discord account.

??? question "Why did Discord linking fail?"
    If the portal says that Discord account is already linked elsewhere, sign in to the other MeshMapper account or ask a Global Admin for help. If the sign-in expired or was cancelled, start the connection again from the portal. Do not create a third account to work around it.

??? question "Can I merge or remove duplicate MeshMapper accounts myself?"
    There is no account-merge button in the portal. Pick the account you want to keep and ask a Global Admin to review the duplicate before deleting anything. A Discord account and a companion device can each be linked to only one portal account at a time.

---

## Support & Contributing

??? question "How do I report a bug?"
    You can report bugs by tagging the MeshMapper bot on Discord with `!bug` followed by a description, or through the MeshMapper website and mobile app. See [Report Bugs & Features](report-bugs.md) for more info.

??? question "How can I support MeshMapper?"
    MeshMapper is free, and tips on [Ko-fi](https://ko-fi.com/mralders0n) help pay for the servers and development time. You can also help by wardriving, setting up an observer or bringing your region on board. See [Support MeshMapper](../community/support.md).

??? question "How do I request a feature?"
    Tag the MeshMapper bot on Discord with `!feature` followed by your idea, or through the MeshMapper website or mobile app. See [Report Bugs & Features](report-bugs.md) for more info.

??? question "Where can I get help if my question isn't answered here?"
    Try the [MeshMapper Wiki](../index.md) first. If you still need help, post in the MeshMapper Discord server. You can also tag the @MeshMapper AI bot directly and it will do its best to answer based on the wiki and its training.

??? question "I would like to contribute!"
    Thank you!  Feature requests can be submitted through the MeshMapper AI bot, website, or mobile app (see above).  If you would like to help support the costs of development, servers, hosting, etc., you're welcome to do so via [Ko-fi](https://ko-fi.com/mralders0n). See [Support MeshMapper](../community/support.md) for other ways to help.  Thank you!

---

## Access to Data

??? question "Can I export my regions data?"
    Yes, data can be exported in .csv format through the admin panel.

??? question "Can I scrape for data or call your API's?"
    Unauthorized scraping or access to undocumented API's is strictly prohibited and will result in action being taken to protect MeshMapper's data and servers.

    The publicly available APIs are listed under [Endpoints and key types](../api/keys.md#endpoints-and-key-types), with the kind of key each one needs.

    If a script gets the error "Automated clients are not allowed", [API keys and access](../api/keys.md) explains why and what to use instead.

??? question "Can I have access to the MeshMapper MQTT broker or raw data?"
    MeshMapper does not offer a public raw MQTT feed. For tools that need map coverage data, use the documented [Coverage API](../api/coverage.md) and request an integration key. A region admin can configure a broker that sends observer reports *to* MeshMapper; that is separate from read access to MeshMapper's collected data.

??? question "Is MeshMapper open source?  Can I run a local copy?"
    The MeshMapper wardriving app for Android and iOS is open source.  It can also natively be configured to send wardriving data to additional endpoints outside of MeshMapper.

    The MeshMapper web interface is not open source and cannot be run locally.  The MeshMapper development team has put time, effort, and money into developing a tool that can be used and is accessible to all globally without the requirement/complexity/cost of any per-region/local configuration of code, servers, MQTT engines, hosting, etc.  Part of MeshMapper's appeal is global leaderboards and comparing region by region, which is not possible unless made a global platform.
