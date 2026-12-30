# My MeshMapper (User Portal)

**My MeshMapper** is a self-service portal where wardrivers can create an account, prove ownership of their companion devices, and view and manage the data they have contributed to MeshMapper.

**Portal URL:** [https://portal.meshmapper.net](https://portal.meshmapper.net)

You can also reach it from any region map via **About → My Portal / Sign in**.

---

## Creating an Account

1. Open the portal and choose **Create an account**. If you don’t see that link when signing in from the app, [open the registration page](https://portal.meshmapper.net/?mode=register).
2. Pick a username (3–30 characters; letters, numbers, `_`, `.`, `-`). Your username can't be changed later, and some names like `admin` or `meshmapper` are reserved.
3. Enter your email address and choose a password (at least 12 characters; common passwords, or ones containing your username, email or "MeshMapper", are rejected).
4. Open the link in your **verification email** and press **Confirm email** on the page. The link expires after 24 hours. Opening it alone does not verify your account.
5. Once verified, log in with your username (or email) and password.

!!! tip "No verification email?"
    Allow a few minutes for delivery and check your spam folder. If nothing arrives, **wait an hour** before choosing **Resend verification email**. The mail server may refuse repeated requests.

If you don't see the resend button, try signing in with your email and password. If your account still needs verification, the portal shows the button. For privacy, the general resend notice doesn't confirm whether an account exists or an email went through.

### Reset your password

Choose **Forgot password?** on the login screen, enter your email and press **Send reset link**. Open the link within 1 hour, enter a new password and press **Update password**. Resetting your password signs you out of other browsers, the admin panels, phones signed in by QR code and the mobile app.

!!! info "Upcoming changes to email links"
    If you request the same kind of link again within **10 minutes**, the portal will keep the existing verification or reset link active and skip the extra email. In the browser where you registered or entered the correct password, you may also see a verification email error or the next time you can try again (UTC).

    You'll be able to verify your address, reset your password or confirm an email change even if your browser loses the portal cookie, but you'll still need cookies to sign in.

### Sign in with Discord

You can also use **Sign in with Discord** on the login screen:

- If that Discord account is already linked, you're signed in.
- If its verified email matches an account whose email is verified, it links to that account automatically.
- An account that never verified that email is not linked. You get a new account instead.
- Otherwise a new account is created, with no password.

Under **Settings → Discord** you can **Connect Discord** or **Disconnect**, and turn on **Show my Discord avatar on leaderboards**.

- A Discord-only account can **Set password** at any time.
- While Discord is connected, you can **Remove password (use Discord only)**.
- You must set a password before you can disconnect Discord.

!!! info "One account for the portal and admin panels"
    A region administrator uses the same MeshMapper account for the portal and every [admin panel](../regions/admin-panel.md) they can access. You do not need a separate admin login.

### Sign in a phone with a QR code

If you are signed in on a computer, you can sign in a phone's browser without typing a password or going through Discord on the phone. This helps when Discord won't load on your phone.

1. On the computer, open **Profile Settings → Sign in a phone** and choose **Show code**.
2. Point the phone's camera at the code, tap the link it offers, then tap **Continue**.
3. The phone shows a number. Pick the same number out of the three shown on the computer.

On the phone's login screen, **Sign in with a QR code** shows these steps.

- If you did not scan the code yourself, choose **Deny**. Nobody is signed in until you pick the number.
- A phone signed in this way can view your account and approve the mobile app's sign-in. It cannot change your password, email, Discord link or API key.
- **Phones signed in this way** lists each phone with a **Revoke** button.
- The phone is signed out when it has not been used for a while (30 days at the latest), or when your password changes.

### Admin Invites

If you're invited to be an administrator, you get an invite link. It lasts 7 days and is tied to one email address or Discord account.

- New to MeshMapper? Choose **Create account & accept**.
- Already have an account? Choose **Sign in & accept**.
- Already signed in? Choose **Accept admin access**.

Afterwards, **Go to the admin panel** takes you to [admin.meshmapper.net](https://admin.meshmapper.net).

---

## Linking Your Companion Devices

Linking a device proves you own it and connects that device's wardriving history to your account. MeshMapper uses a cryptographic proof — the portal sends your radio a random one-time challenge (a "nonce"), your radio signs it with its private key, and the server verifies the signature against the public key it already knows for that device. Nobody can claim a device they don't physically control.

The in-browser signing is built on **Liam Cottle's [meshcore.js](https://github.com/meshcore-dev/meshcore.js) library**, specifically his [companion_sign_data.js example](https://github.com/meshcore-dev/meshcore.js/blob/master/examples/companion_sign_data.js) — thanks Liam!

**To link a device:**

1. Log in to the portal and choose **Link a companion**.
2. Choose **Connect over Bluetooth**, or **USB instead**. If the companion is connected to your phone, close the MeshCore app on it first.
3. The portal sends a one-time challenge to your radio, which signs it and returns the signature. This happens automatically in a few seconds. The challenge expires after 2 minutes.
4. Done! The device shows up under **Your companions** using its own name.

You can also sign in and link companions from the MeshMapper mobile app. The app shows up under **Settings → Connected apps**, where you can **Revoke** it. Other sites you signed in to with your MeshMapper account, such as the packet analyzer, are listed there too.

**Browser requirements:**

Device linking uses the Web Serial / Web Bluetooth APIs, which are only available in certain browsers. You **must** use:

| Platform | Browser |
| --- | --- |
| **Mac / Windows** | **Chrome** (or another browser with Web Serial/Web Bluetooth support, e.g. Edge) |
| **Android** | **Chrome** |
| **iOS** | **[Bluefy](https://apps.apple.com/us/app/bluefy-web-ble-browser/id1492822055)** (Safari and Chrome on iOS do not support Web Bluetooth) |

**Notes:**

- Your radio should be running reasonably recent MeshCore firmware that supports signing.
- A device can only ever be linked to **one** account. If your device shows as already linked and you believe that's wrong, contact a Global Admin on Discord.
- You can link multiple devices to one account, and unlink a device at any time.
- Points from a newly linked radio move onto your account the next time the leaderboard updates, which can take up to 24 hours. Unlinking works the same way.

!!! tip "Bluetooth linking fails on Mac or Windows?"
    Close any other app connected to the radio and let the portal finish trying to connect. If pairing still fails, forget the companion in your computer’s Bluetooth settings, then pair it again from the portal. You can also use a USB data cable.

---

## What You Can Do

The portal has these tabs: **Overview**, **Regions**, **Sessions**, **Companions**, **Repeaters** and **Profile Settings**.

- **Overview**: your points, grid squares mapped, regions driven, companions and awards.
- **Regions**: the regions you've driven. **View on map** opens that region's map with only your pings. A "Showing all your pings" banner appears; click **Exit** to go back to the normal map.
- **Sessions**: your wardriving sessions across every region, 50 per page. You can search, filter by region, and sort by **Newest first**, **Oldest first** or **Most pings**. Use **View** to see a session on the map, or **Delete** to remove its pings.
- **Companions**: the devices linked to your account.
- **Repeaters** ("Repeaters you administer"): repeaters you've logged in to as admin from the app. Use **Edit** to set Hardware, Antenna, Transmit power, Height above ground, Power source (Mains, Solar, Battery or PoE) and a Site note (up to 200 characters). Use **Remove claim** to drop a repeater.
- **Profile Settings**: set your **Leaderboard display name**. It is shown publicly and must be unique (up to 60 characters, and it can't be "Anonymous"). You can also change your email or your password.

**Changing your email** takes two steps, so nobody at an unlocked computer can take your account:

1. A link goes to your **current** address. Open it and press **Yes, change my email**.
2. A second link then goes to the **new** address. Open it and press **Confirm this email**.

Your email stays the same until both are done. When it changes, every browser is signed out (the portal, the admin panels and phones signed in by QR code) and you sign in again. The mobile app stays signed in.

**Changing your password** signs out your other browsers, the admin panels, phones signed in by QR code and the mobile app. The browser you made the change in stays signed in.

To delete everything, use **Danger zone → Delete ALL my pings**. It asks you to confirm twice. Deletions apply across all regions and the map updates immediately.

!!! warning "Deletions are permanent"
    Deleting pings from the portal permanently removes them from MeshMapper's coverage data. There is no undo.

---

## Privacy

The portal only ever shows you data belonging to devices you have cryptographically proven you own. Region administrators can still manage data within their own regions (see [Admin Portal](../regions/admin-panel.md)).

Your display name is public; your username and email are not. To hide your name on the map and leaderboards, turn on [Anonymous Mode](../app/connection-guide.md#anonymous-mode) in the app.

For questions or problems with the portal, ask in the [MeshMapper Discord](https://discord.gg/tyXbecdxgr).
