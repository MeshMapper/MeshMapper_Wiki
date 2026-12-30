# Troubleshooting

If you're having trouble with MeshMapper, you're in the right place. Browse the common issues below, or use the resources at the bottom of this page to get further help.

---

## Map & Coverage

/// details | My repeater isn't showing on the map.
    type: question
    attrs: {id: repeater-not-showing}

Repeaters appear on the map once their adverts are heard through a connected observer. Try the following:

- Force an advert from your repeater.
- Confirm the region has at least one active observer by opening **Region → Observers** on the map. A repeater's advert must be picked up by one of these observers. If observers are missing, contact your region's administrator, as the region may only accept data from a list of chosen observers.
- If the repeater or observer was recently added, give it a few minutes to be picked up.
- Ensure the repeater has a name and location coordinates configured. Repeaters without a location are recorded but not placed on the map.
- The region may have **New Repeaters Enter Pending** enabled (shown in **Region → Region Info**), in which case the region administrator must approve the repeater before it appears.
- Repeaters well outside a region's area may not be added to the map, as an anti-spam/anti-misconfiguration measure. Please check with your region's administrator.

If your repeater or room server is also an observer, it may not "hear" its own advert.  Another observer must be within range to pick up its advert and display it on the map. If there are no other observers nearby, you can relay the repeater's advert from a companion by using the MeshCore app, select the ellipses beside the repeater, select "Share", and then select "Zero Hop Advert".  When this is the case, however, this repeater will eventually become stale and get removed.  This process must be repeated regularly.

If it still doesn't appear, contact your region's administrator.
///

/// details | My repeater shows as Ambiguous.
    type: question
    attrs: {id: repeater-excluded}

As a region's mesh network grows, two repeaters can end up sharing the same short ID. When MeshMapper can't tell your repeater apart from another at the ID width it advertises, it marks it **Ambiguous**, because pings can't be credited to it with certainty. See [Duplicate Repeater IDs](../map/duplicate-repeater-ids.md) for a full explanation and how to fix it.
///

/// details | The map is slow or unresponsive on my device.
    type: question
    attrs: {id: map-slow}

Large regions with lots of data can be demanding on older devices or slow connections. Try the following:

- **Coverage Only Mode**: A "Switch to Coverage Only" button appears on the loading screen. This loads just the coverage grid without the interactive data, significantly reducing resource usage.
- **Grid Mode**: Use **Simplified** (300 m squares) instead of **Detailed** (100 m) under **Grid Mode** in [Settings](../map/layers.md#settings).
- **Filter by time**: Use **Filter → Time → Show data from** to limit data to a recent range (e.g. Last 30 days).
///

/// details | Grid squares are showing unexpected colours.
    type: question
    attrs: {id: unexpected-colours}

Grid square colours depend on the active **Coverage Mode**:

- **Standard**: Colours represent ping type (green=BIDIR, cyan=DISC/TRACE, orange=TX, purple=RX, grey=DEAD, red=DROP)
- **Effective Coverage**: Averaged quality score (green=high quality, red=low quality)
- **Signal Strength**: Based on SNR (green=strong, red=weak)
- **Ping Age**: Based on data recency (green=recent, red=stale)
- **Noise Floor**: Based on RF noise relative to each companion's baseline (green=quiet, red=loud)

Check which mode is selected in the **Coverage Mode** section of the Layer Control.

If data seems to be missing, also check the **Freq** radio preset in the navigation bar, **Hide Missing-Repeater Data** in Settings, and any active filters (such as **ID width**).
///

/// details | Visualize Live isn't drawing lines between some repeaters, or doesn't seem to show all packet paths.
    type: question
    attrs: {id: live-visualization-lines}

**Insights → Visualize Live** can only draw paths through repeaters whose ID matches exactly one repeater. Hops through **Ambiguous** repeaters (IDs shared with another repeater) are skipped, because MeshMapper can't tell which repeater was actually involved. This is the same logic used elsewhere in MeshMapper; see [The Rules](../map/duplicate-repeater-ids.md#the-rules).
///

/// details | I'm not seeing repeater neighbours, or the associations are old (orange).
    type: question
    attrs: {id: no-neighbours}

MeshMapper works out a repeater's neighbours from the paths of packets its observers hear. A packet needs to travel between two or more repeaters before reaching an observer.  For example, an advert that goes directly from repeater to observer has no hops, therefore no neighbour information is available.  However, if that same advert hops to a different repeater first and then to the observer, one neighbour association can be made.  The more observers and repeaters a region has, the more neighbour information is recorded.

Neighbour lines are **green** when seen in the last 3 days and **orange** when older; they disappear once the region's retention window closes. Repeaters can also report their neighbours directly (**blue**), or a wardriver's app can upload them (**purple**). Links to Ambiguous repeaters aren't drawn. See [Links Between Repeaters](../map/visuals.md#links-between-repeaters).
///

---

## Mobile App

### Connection Issues

/// details | Verification stops before the radio connects
    type: question
    attrs: {id: verification-stops-before-the-radio-connects}

Open **Settings → Installation Status**. The [app verification guide](../app/verification.md) explains Android key errors, personal upload requests and how to record offline while you wait.
///

/// details | The app won't connect to my radio, or shows "No devices found".
    type: question
    attrs: {id: app-wont-connect}

**Possible causes:**
{: #no-devices-found-when-scanning }

- Radio is not powered on or out of BLE range (typically 10-30m)
- Bluetooth is disabled on your phone (the Connect tab shows **Bluetooth is Off**)
- Location Services are off (the Connect tab shows **Location Services Disabled**)
- Android: Location permission not granted (required for BLE scanning)
- Another app/device is already connected (MeshCore only supports one BLE connection at a time)

**Solutions:**

1. Check Bluetooth and Location are enabled in system settings.
2. Make sure your radio is powered on and nearby, and disconnect any other app that is connected to it.
3. Toggle Bluetooth off and on again.
4. Power cycle your radio and scan again.
5. Restart the MeshMapper app.
6. If pairing fails repeatedly, remove the device from your phone's Bluetooth settings and re-pair.

If the Connect tab shows **Region Not Available** instead of a device list, you are outside every MeshMapper zone. See [I'm outside of a region](#outside-region).

See the [Connection Guide](../app/connection-guide.md) for detailed pairing instructions.
///

/// details | Connection fails at "Device Info" step
    type: question
    attrs: {id: connection-fails-at-device-info-step}

The step reads **Querying device info...** on screen. It retrieves your radio's public key (required for API auth). If this fails, the entire connection fails.

**Causes:** Firmware compatibility issue or transient BLE error

**Solutions:**

- Try connecting again (transient errors often resolve on retry)
- Verify your radio runs MeshCore firmware with companion protocol support
- Power cycle the radio if the problem persists
///

/// details | Connection fails at "Session Acquisition" step
    type: question
    attrs: {id: connection-fails-at-session-acquisition-step}

The step reads **Acquiring API slot...** on screen. It authenticates with the MeshMapper API.

If MeshMapper can't be reached at all, the screen shows **Server Unreachable**: check your internet connection, try again, or use Offline Mode. Otherwise the app shows the server's reason:

| Message | What to do |
|---------|------------|
| "Unknown device. Please advertise yourself on the mesh using the official MeshCore app." | Send an advert from the MeshCore app so MeshMapper learns your radio, then try again |
| "App version outdated. Please update to the latest version." | Update the app |
| "Your phone's clock is out of sync. Turn on automatic date and time in your phone settings." | Turn on automatic date and time |
| "GPS signal is weak (need <50m). Waiting for a stronger signal..." | Wait for a better fix, or move somewhere with a clearer sky view |
| "Device clock error. Power-cycle your device to reset it." (or the server's own wording) | Power-cycle your radio |
| “This session has no TX slot.” | Use Discovery or Trace. To send flood pings, reconnect when a slot is available. |
| "This zone is currently disabled. Try again later." | Try later |
| "Rate limited. Please slow down." | Wait a moment before reconnecting |
| "Service is under maintenance. Try again later." | Use Offline Mode during maintenance |
///

/// details | Bluetooth disconnects unexpectedly
    type: question
    attrs: {id: bluetooth-disconnects-unexpectedly}

**Causes:**

- Out of Bluetooth range
- Radio battery died
- Transient BLE error
- iOS: Aggressive background app management

**What happens:**

- Auto-reconnect up to **3 attempts** (3 seconds apart, 30-second overall limit)
- Session, upload queue, and noise floor data are **preserved**
- If auto-reconnect fails → full disconnect cleanup, manual reconnect needed
///

### GPS Issues

/// details | GPS isn't locking, accuracy is poor, or the status bar stays on "GPS...".
    type: question
    attrs: {id: gps-accuracy}

**Causes:**
{: #status-bar-shows-gps-and-never-resolves }

- Location permission denied
- GPS/Location services disabled
- Indoors with poor reception

**Solutions:**

- Check location permission is granted for MeshMapper. If it was permanently denied, a snackbar appears ("Location permission is disabled in system settings.") with a **Settings** button.
- Enable Location Services system-wide. On Android, ensure location mode is set to "High accuracy."
- Move to an area with a clear view of the sky (away from tall buildings or dense tree cover).
- Wait a minute or two for the GPS to get a solid fix before starting a session. Fixes less accurate than 50 m are rejected.
///

/// details | The app says I'm outside of a region, or the zone shows an orange dash.
    type: question
    attrs: {id: outside-region}

You are outside any registered MeshMapper zone. You need to be within a registered region to start an online wardriving session.
{: #zone-shows-orange-dash-outside-coverage-area }

- Tap the GPS chip to see the nearest zone's name and distance.
- The Connect tab shows **Region Not Available**, with a **Request Region Onboarding** button. If there isn't a region near you, you can [request one](../regions/onboarding.md).
- Travel to a registered zone, or use Offline Mode to wardrive in unregistered areas.
///

/// details | "Phone Clock Out of Sync" or "Weak GPS Signal"
    type: question
    attrs: {id: phone-clock-out-of-sync-or-weak-gps-signal}

A zone check can fail in two related ways:

- **Phone Clock Out of Sync**: your location looks out of date because your phone's clock is wrong. This is a time problem, not a GPS problem. Turn on automatic date and time (and time zone), then tap **Retry Zone Check**.
- **Weak GPS Signal**: zone checks need accuracy better than 50m. Move to improve accuracy, then tap **Retry Zone Check**.

Pings themselves need accuracy of 100m or better, plus the minimum distance since your last ping.

**Solutions:**

- Make sure GPS is actively tracking
- iOS: Turn on Background Location in Settings > General for continuous tracking
///

### Ping Issues

/// details | "Send Ping" button is disabled
    type: question
    attrs: {id: send-ping-button-is-disabled}

A hint under the buttons explains most blocks. Check these requirements:

- **External antenna not set** ("Select antenna option") — Choose Yes or No in the Controls panel
- **Power level not set** ("Select power level in Connect tab") — Device model was not recognized. Pick your power level in the Connect tab.
- **Not connected** — Need an active connection to your radio
- **No GPS lock** ("Waiting for GPS") — App needs a valid GPS position
- **GPS accuracy too low** ("GPS signal is weak") — Accuracy is worse than 100m. Move to a location with better reception.
- **Airborne** ("Airborne, wardriving blocked") — Wardriving from an aircraft is blocked
- **Offline Mode** saves Discovery and Trace data locally. Go online and connect with a TX slot to send flood pings.
- **Flood unavailable** means Send Ping, Active and Hybrid are unavailable. If all TX slots are taken, reconnect when one is free. If the regional admin has disabled Flood Traffic, use Discovery or Trace.
- **Controls locked** — A ping is in progress (its 5-second listening window). The buttons do not wait for the upload.
- **Cooldown active** — Brief cooldown after a manual ping (15s) or after stopping Active/Hybrid Mode (5s)
///

/// details | "No repeaters heard" on every ping
    type: question
    attrs: {id: no-repeaters-heard-on-every-ping}

**Causes:**

- No MeshCore repeaters in range
- Antenna not connected or poorly oriented
- Signal blocked by terrain or buildings
- Repeaters on a different channel

**Solutions:**

- Try Discovery Mode to query nearby repeaters directly
- Check antenna connection
- Move to a location with known repeater coverage
///

/// details | Pings are being skipped in auto-ping mode
    type: question
    attrs: {id: pings-are-being-skipped-in-auto-ping-mode}

This is **normal behavior**:

- Pings are **Skipped** when you haven't moved the minimum distance (default 25m)
- Pings are **Deferred** by Smart Pinging when your square already has recent coverage. See [Smart Pinging](../app/wardriving-modes.md#smart-pinging).
- If "Auto-Stop After Idle" is enabled, auto-ping stops entirely after 30 minutes without movement
///

### Data Upload Issues

If your phone has internet but the app says **Server Unreachable**, the app could not reach MeshMapper's services. Try again after checking [system status](system-status.md), or use offline mode and upload the saved session later. A working browser connection alone does not prove the MeshMapper service is reachable.

If pings are missing from the map, check that the upload queue has cleared, the correct region map and time filters are selected, and your session was inside an active region. The map and leaderboards update on different schedules. See the upload checks below before repeating a drive.

/// details | Queue keeps growing but nothing uploads
    type: question
    attrs: {id: queue-keeps-growing-but-nothing-uploads}

**Causes:**

- Poor or no internet connection
- API in maintenance mode

**Solutions:**

- Check internet connection
- Tap the **Force upload** button (cloud icon) in Settings > Data > Queued Pings
- Switch to Offline Mode during maintenance

An expired session refreshes itself, so you don't need to reconnect for that.
///

/// details | Data uploaded but not appearing on meshmapper.net
    type: question
    attrs: {id: data-uploaded-but-not-appearing-on-meshmappernet}

- Server-side processing may take a few minutes
- Check the [MeshMapper Discord](https://discord.gg/tyXbecdxgr) for status updates if data still doesn't appear
///

### Audio Issues

/// details | No sound on ping events
    type: question
    attrs: {id: no-sound-on-ping-events}

**Causes:**

- Sound notifications disabled in Settings
- The individual sound (Ping Sent, Response Received, Disconnect Alert) is switched off
- Phone media volume turned down
- Another app has exclusive audio focus

**Solutions:**

- Enable in Settings > General > Sound Notifications, and check the three sounds under it
- Check phone media volume
///

/// details | Audio hangs or freezes
    type: question
    attrs: {id: audio-hangs-or-freezes}

- App has a 3-second timeout protection
- On a timeout, the app automatically resets the audio session and reloads the sounds
- If it persists, toggle Sound Notifications off and on in Settings
///

### Debug Logging

To capture detailed logs for a bug report:

1. Go to **Settings > About & Support > Debug Logs**
2. Enable **Debug Logs** (orange "LOGGING" badge confirms)
3. Reproduce the issue
4. Use **Submit Feedback** (Settings > About & Support) or the **Upload** button in the Debug Logs section

Logs include timestamped entries for BLE communication, GPS events, ping lifecycle, API calls, and more.

---

## Administration

/// details | I can't access the admin portal.
    type: question
    attrs: {id: cant-access-admin}

The admin panel (**Region → Admin Panel** on the map) is only available to region administrators. Sign in with your My MeshMapper account, or with **Sign in with Discord**. Forgot your password? Use **Forgot password?** to reset it yourself.

If you believe you should have access, confirm with the person who set up the region or contact a Global Admin on Discord. See [Finding Your Region's Administrators](region-admins.md) to find your region's admin.
///

/// details | Observer data isn't coming through.
    type: question
    attrs: {id: observer-not-working}

If your observer isn't forwarding data:

1. Check that the observer device is running and connected to the MQTT broker.
2. Verify the MQTT topic and credentials in your observer configuration.
3. Open **Region → Observers** on the map to see if the observer is listed and when it last reported.

See [MeshMapper MQTT Setup](../observers/index.md) for configuration details.
///

---

## Getting More Help

If you can't find the answer here, there are several ways to get support:

- **Wiki**: Browse the full wiki documentation.
- **AI Bot (@MeshMapper)**: The MeshMapper AI bot on Discord can answer many questions. Send it a DM, tag it in a public message, or reply to a message and tag it.
- **Discord Community**: The MeshMapper community on Discord is knowledgeable and very helpful. Post your question in the appropriate channel and someone will be able to help you out.
- **Region Administrator**: For issues specific to your region (settings, configuration, etc.), reach out to your [region's administrator](region-admins.md). If they're unavailable, tag `@Global Admins` in the MeshMapper Discord server. Global Admins have access to assist any region.

### Reporting Bugs

Notice a bug? You can submit a ticket using the guided form on the [Report Bugs & Features](report-bugs.md) page, or tag the MeshMapper AI bot on Discord with **`!bug`** followed by a description.

To report a bug from the app:

1. Go to **Settings > About & Support > Submit Feedback**
2. Choose **Bug** (or **Feature**), add a short title, and describe the issue (what you expected vs what happened)
3. Optionally switch on **Include with feedback** and select which log files to include
4. Submit — a confirmation toast appears with a "View" link to track your report

You can also report issues on [**GitHub**](https://github.com/MeshMapper/MeshMapper_Project) and [**Discord**](https://discord.gg/tyXbecdxgr).

### Feature Requests

MeshMapper was built using suggestions from the community. If you have an idea, tag the AI bot with **`!feature`** followed by your suggestion, or submit it through the website or mobile app.

> Due to the size and activity of the community, these are the **only methods** to submit tickets. The developers may miss the request if sent any other way.
