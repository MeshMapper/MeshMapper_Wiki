# Defining a Region's Boundary

Every region needs a boundary. It decides where wardriving counts for the region, and what's drawn as the region's border on the map.

The easiest way is **Load Boundary**, which builds the boundary from real state/province, county or local borders. You can also draw one by hand. A region is its boundary: there is no radius, and a region can't be saved without a boundary.

!!! tip "Coordinate with your neighbours"
    Regions can't overlap and shouldn't leave gaps between them, so coordinate with neighbouring region administrators. Following the same borders (e.g. county lines) lets wardrivers cross from one region to the next without interruption.

## Opening the Editor

Open your region's admin panel, go to **Settings**, and expand **Region Boundary** (the last section). Click **Save All Settings** when you're done. You can't save while a boundary edit is still open; click **Done** on the map first.

Before a big change, click **Export GeoJSON** to download the current boundary. The history records that the boundary changed, but it doesn't keep a copy of the old shape. If you lose a boundary, ask a global administrator for help.

## If a boundary overlaps another region

When you click **Save All Settings**, MeshMapper checks the outline against neighbouring regions. This applies whether you used **Load Boundary**, **Draw Boundary** or **Import GeoJSON**.

The panel refuses a new overlap that covers more than **10% of either region**. For example, a strip that covers 3% of your region but 15% of your neighbour's is over the limit. If the overlap already exceeds the limit, you can keep the shared area the same or shrink it.

If the save is refused, look for the region named in the message. Pull your outline back to the agreed border, click **Done** and save again. If the check times out or is unavailable, try saving again later. If MeshMapper can't measure a neighbouring boundary, ask the MeshMapper team for help.

!!! tip "Keeping your drawing"
    If you see **Discard drawing**, the editor has reopened your unsaved outline. You can adjust it or click **Discard drawing** to reload the saved boundary. Review any other settings you changed before saving again.

If the two maps disagree about where the border belongs, see [how to agree on a shared border](../help/faq.md#boundary-overlap).

## Load Boundary (Recommended)

  1. Check the **Country** code (two letters) above the map.
  2. **Drag the pin** to the middle of your region. The borders around it load automatically, or click **Load Boundary**.
  3. Choose **State/Prov**, **County** (default) or **Local** for smaller areas where available.
  4. **Click the green areas** you want, or Ctrl/Shift-drag a box around several. Use the arrows around the pin to load more areas.
  5. Click **Use selected** to merge them into one boundary.

On the map, **purple** is existing regions, **green** is areas you can pick, and **blue** is your selection. Areas that belong to another region can't be picked.

When there are no borders at your chosen level, the editor tries the next broader level. If loading fails, try again or draw by hand. Clicking the same arrow again retries the same area.

### Coastlines and Islands

Some unincorporated areas have separate islands. Pick the islands you need, then click **Use selected**.

  - **Fill water between** (under **Advanced**): when merging, fills water between islands and the mainland.
  - **Extend over water**: sketch an area over water and add it to the boundary.

## Drawing or Editing by Hand

  - **Draw**: under **Advanced Mapping**, click **Draw Boundary**. Click the map to add points, then press Enter or click **Finish**. Press Esc to cancel.
  - **Edit**: click **Edit** on the map. Drag points to move them. Click a grey dot or double-click an edge to add a point. Press Delete or right-click to remove one (or use **Delete point(s)**). Click **Done**, then **Save All Settings**.
  - **Clear**: click **Clear** to remove the boundary and start again.

## Custom GeoJSON (Special Circumstances Only)

Custom GeoJSON boundaries are only accepted in special circumstances. Use **Load Boundary** unless the MeshMapper team has asked you to import a file.

To import one, click **Import GeoJSON** under **Advanced Mapping**, then upload the file or paste its contents and click **Import**.

  - Accepted: `Polygon`, `MultiPolygon`, `Feature` and `FeatureCollection`.
  - The largest area becomes the boundary; others appear as dashed outlines you can click to use instead.
  - Only one outline is saved, and holes are ignored.
  - Files aren't simplified, so very detailed files may slow your browser.

## Example: Coordinated Regions

The regions between roughly Houston, Texas and Pensacola, Florida share county-based borders, so a wardriver can drive from west of Houston to past Pensacola without interruption.

![Multiple regions with coordinated boundaries](../assets/regions/region-boundaries-coordination.png "Multiple regions with coordinated boundaries")
