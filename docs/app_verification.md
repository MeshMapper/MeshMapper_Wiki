# How MeshMapper verifies your app

MeshMapper checks whether this installation can upload drives before it connects to your radio online. Most phones complete the check automatically, without a MeshMapper account. If you see a verification message before your radio connects, start with the phone. You don't need to change your radio settings.

## If automatic verification fails

- **Android couldn't create the verification key.** Tap **Retry verification**. If Android fails to create the key twice during setup, MeshMapper offers personal uploads. Your device or Android version may lack hardware key attestation. Two failed attempts alone can't tell us why.
- **Automatic verification is unavailable.** Check **Settings → Installation Status** for details. For example, Android may report an unlocked bootloader, or MeshMapper may not recognize the signing key for your version of Android. If offered, you can request personal uploads.
- **Connection interrupted.** Check your internet connection and retry. A network outage doesn't make an installation eligible for personal uploads.
- **Uploads paused.** Follow the instructions on the screen. If you see **Request review by email**, you can ask for a review. Signing in won't remove a block.

!!! tip "Ready to drive?"
    Choose **Go Offline** to connect to your radio and record on your phone. Once you have upload access, open **Settings → Data → [Offline Sessions](app_settings_reference.md#offline-sessions)** and choose the recording you want to upload. Approval won't send saved drives automatically.

## Request personal uploads

Personal approval lets you submit your own drives from this installation. You need a [My MeshMapper account](portal.md) for this option.

1. Choose **Sign in with MeshMapper** and sign in through the MeshMapper Portal in your browser. If you're already signed in, choose **Request personal uploads**. On earlier 1.5 beta builds, open **Installation Status** and choose **Sign in for uploads**.
2. Return to the app. Check the account shown under **Allow personal uploads?** If the prompt isn't open, choose **Request personal uploads** in **Settings → Installation Status**.
3. Tap **Continue in browser** and confirm the request in the portal. Signing in by itself doesn't give the app upload permission.
4. Return to MeshMapper to see the result. Some requests are approved automatically. If you see **Awaiting approval**, an administrator needs to review your request. Use **Check approval** in **Installation Status** to check again.
5. Once approved, go back to **Connect** and connect to your radio. You can check which account approved uploads at any time in **Settings → Installation Status**.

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
