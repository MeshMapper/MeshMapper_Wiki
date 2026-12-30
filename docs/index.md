# Welcome to MeshMapper!

**MeshMapper** is a community-driven visualization and analytics platform designed for the **MeshCore** LoRa mesh network. It provides real-time mapping of network coverage and repeater performance, helping communities build more robust and efficient mesh networks.

## What is MeshMapper?

At its core, MeshMapper is a web-based map that aggregates data collected by users "wardriving" (or "warwalking", etc.) their local area. Unlike simple node maps that just show where a device is, MeshMapper visualizes **actual RF coverage**.

It answers critical questions for mesh operators:

  - *"Can I reach the mesh from here?"*
  - *"Which repeater is providing the best coverage?"*
  - *"Where are the dead zones in our city?"*

## Administration

Powerful administration options allow regions (or multiregion groups) to manage their own map and its data. See the [Admin Panel](regions/admin-panel.md) guide for what region administrators can do.

## Core Principles

MeshMapper was designed to provide realistically reliable data without making assumptions.

  - **Duplicate Repeaters:** If a repeater with a [duplicate ID](map/duplicate-repeater-ids.md) is detected on the mesh, coverage data is never directly associated with it. Mapping tools will suggest which repeater was actually involved, but no concrete link will ever be made.
  - **Association:** For every data point, repeaters involved in its transmission are associated based on their GPS coordinates. **If a repeater is ever relocated, all links to its coverage data are broken** to ensure actual coverage is not skewed.
  - **Authentication:** Every wardriving session is validated against known mesh nodes.
  - **Privacy:** Wardriving pings do not broadcast your GPS position over the air by default — coordinates travel only to the MeshMapper server. Wardrivers can also view and delete the data they've contributed at any time through the [My MeshMapper portal](community/portal.md).

MeshMapper believes each region should own and control how its data is presented. If a region chooses to bypass the logic that limits false or misleading data, that's their choice, and visitors to their map will be warned. Repeater owners can easily [opt out of being publicly listed](map/layers.md#private-repeaters) on the map.

## The Wardriving App

Data is collected using the **MeshMapper Wardriver** app, available for both iOS and Android.

[Download on the App Store](https://apps.apple.com/us/app/meshmapper/id6758073991) | [Get it on Google Play](https://play.google.com/store/apps/details?id=net.meshmapper.app)

See the [Privacy Policy](privacy.md) for what the app collects and how it's used.

## The Basics

  - **The Session**: When you connect, the region assigns your session a TX slot if one is available. Manual pings, Active and Hybrid need a slot and Flood Traffic. Without a slot you can still use [Discovery](app/wardriving-modes.md#discovery-mode) and [Trace](app/wardriving-modes.md#trace-mode).
  - **The Ping**: Discovery asks nearby repeaters for a direct reply and records mesh traffic it hears. Trace checks a specific repeater.
  - **The Mesh**: Manual pings, Active and the flood part of Hybrid send messages that repeaters can forward across the mesh.
  - **The Ingest**: Specialized "Observer" nodes connected to the map server (via MQTT) listen for these packets and report them to MeshMapper.
  - **The Map**: Data from the app is compared with what was heard on the mesh, and the results are displayed on the map in near-real-time. See [Ping Types Defined](map/visuals.md#ping-types-defined) for the different levels of coverage MeshMapper can detect.

[Check out the YOW - Ottawa map](https://yow.meshmapper.net) and adjust the map layers to see just how powerful MeshMapper is!

## Purpose & Goals

### 1. Network Optimization
By visualizing signal paths and dead zones, repeater operators can adjust antenna placement, upgrade hardware, or deploy new repeaters in areas that actually need them.

### 2. Hardware Validation
The map provides objective data on hardware performance. You can see exactly how far a specific repeater can be heard, or compare the performance of different antennas in real-world conditions.

### 3. Community
Every wardriver helps fill in the picture for their local mesh. You can see your own contributions on the map and manage your profile and data through the [My MeshMapper portal](community/portal.md). [Leaderboards](community/leaderboards.md) and [awards](community/awards.md) recognize contributors along the way.

## Developers

MeshMapper is developed by **MrAlders0n** of the Greater Ottawa Mesh Radio Enthusiasts. The backend was started together with **CSP-Tom**, who has since moved on, and MrAlders0n continues that work. MeshMapper is 100% free to use.

!!! tip "Support MeshMapper"
    Your support helps cover the servers and development time needed to keep up with the rapid global growth. If MeshMapper has helped you, a tip on Ko-fi goes a long way. See [Support MeshMapper](community/support.md) for other ways to help.

    [:fontawesome-solid-mug-hot: Support MeshMapper on Ko-fi](https://ko-fi.com/mralders0n){ .md-button .md-button--primary target="_blank" rel="noopener" }
