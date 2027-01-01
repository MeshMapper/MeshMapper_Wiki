# How MeshMapper verifies your app

MeshMapper checks whether this installation can upload drives before it connects to your radio online. Most phones complete the check automatically, without a MeshMapper account. If you see a verification message before your radio connects, start with the phone. You don't need to change your radio settings.

## If automatic verification fails

- **Unable to verify installation.** Tap **Retry verification**. During initial setup, two consecutive failures of the same kind can open the personal upload option. This includes two attempts where Android has no verification keys available. You can retry right away.
- **Android verification unavailable.** If you only see **Retry verification**, follow the advice on screen. Some errors need an internet connection or an Android update. Earlier app builds also show this screen when Android runs out of verification keys. If it persists, keep your offline sessions, check for an app update and send your debug log to [support](mailto:support@meshmapper.net). Signing out won't change which options appear.
- **Automatic verification is unavailable.** Check **Settings → Installation Status** for details. For example, Android may report an unlocked bootloader, or MeshMapper may not recognize the signing key for your version of Android. If offered, you can request personal uploads.
- **Connection interrupted.** Check your internet connection and retry. A network outage doesn't make an installation eligible for personal uploads.
- **Uploads paused.** Follow the instructions on the screen. If you see **Request review by email**, you can ask for a review. Signing in won't remove a block.

!!! tip "Ready to drive?"
    Choose **Go Offline** to connect to your radio and record on your phone. Once you have upload access, open **Settings → Data → [Offline Sessions](app_settings_reference.md#offline-sessions)** and choose the recording you want to upload. Approval won't send saved drives automatically.

## Request personal uploads

Follow these steps when MeshMapper offers **Sign in with MeshMapper** or **Request personal uploads**. Personal approval lets you upload your own drives from this installation. You can sign in to [My MeshMapper](portal.md) and request permission in **one browser visit**.

### If you need to sign in

1. Tap **Sign in with MeshMapper** on the verification screen, or **Sign in for uploads** in **Settings → Installation Status**.
2. In the MeshMapper Portal, sign in or choose **Create an account**. Stay in the browser until you see **Request personal uploads?**
3. Check the account name and permissions, then tap **Connect and request uploads**. Signing in alone doesn't give the app upload access.

### If you're already signed in to the app

1. Tap **Request personal uploads**. If you started from **Installation Status**, tap **Continue in browser** when prompted.
2. Sign in to the portal with the same account you use in the app.
3. Check the account name, then tap **Request personal uploads**. You may see **Allow personal uploads** instead.

### Check the result

The portal opens MeshMapper automatically. If you stay in the browser, tap **Open MeshMapper** or **Return to the app**. Check the app for the decision. The browser only confirms your choice.

- **Personal uploads approved.** Check the account name, then tap **Back to Connect** or open the **Connect** tab. Connect your radio when you're ready.
- **Awaiting approval.** An administrator needs to review your request. Open **Settings → Installation Status** and tap **Check approval** later.
- **Waiting for browser confirmation.** Finish the request in your browser. If you closed the tab, tap **Cancel request** in the app and start again.
- **Couldn't confirm this request.** Sign in again to start a new request. You can do this from **Settings → Installation Status**.

!!! note "Earlier 1.5 beta builds"
    The portal may return you to the app after sign-in. If you see **Allow personal uploads?** in the app, tap **Continue in browser** to finish the request.

You can withdraw permission in the portal under **Settings → Connected apps**. A new phone or a reinstall that loses the original key needs its own verification or approval.

## Why we changed how uploads work

Older versions used an app key shared by many installations. That made it difficult to investigate a disputed drive or stop one source of abusive uploads without affecting other drivers. Starting with version 1.5, each installation has its own signing key. This helps MeshMapper check where a submission came from, prevent duplicate credit and handle problems with one installation at a time.

## How the check works

MeshMapper sends the app a one-time challenge. The app creates a signing key on your phone and sends back the public part, a signature and evidence from the phone. The private part stays on the phone. After the server checks the response, it grants temporary access. The app signs upload requests so the server can check they came from the same installation.

### Android hardware key attestation

Some phones can create a key inside protected hardware and provide a certificate that describes how the key is protected. This proof is called [hardware key attestation](https://developer.android.com/privacy-and-security/security-key-attestation). MeshMapper's server checks the certificates, the app signature and build, and information about Android and its boot state.

MeshMapper uses Android's built-in key attestation. It doesn't use Google Play Integrity or require a Google account for this check. Installing the APK from GitHub doesn't by itself mean you need personal approval.

### iPhone

On iPhone, MeshMapper uses [Apple App Attest](https://developer.apple.com/documentation/devicecheck/establishing-your-app-s-integrity) to check the app installation. If the phone can't use App Attest, the app can offer the same personal upload request.

## What stays private

MeshMapper stores an installation identifier, public keys and verification results. Personal uploads also link the installation privately to the account that gave consent. These verification records aren't shown on the map or leaderboard. Signing in to manage a companion is separate from granting upload permission.

See [App verification in the privacy policy](privacy.md#app-verification) for details about the information recorded and who can review it.
