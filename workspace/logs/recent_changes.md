# Recent changes deployed during the log window

## Release b7c30de — deployed 2026-08-02 01:30 UTC

- **Frontend:** Renamed all test hook attributes from `data-test="..."` to `data-testid="..."` across the inventory and cart components, to align with the new component library convention.
  - Files: `src/components/InventoryItem.jsx`, `src/components/CartItem.jsx`
- **Backend:** Minor logging improvements in `payment.client` (retry attempts now logged individually). No behavioural change.
- **Infra:** None.

## Release 4f9ac21 — deployed 2026-07-28 (previous)

- No changes to checkout tax calculation.
- No changes to search rendering.

## Known open items (from the backlog, unrelated to these releases)

- Checkout tax computation was refactored on 2026-07-20; a ticket exists noting "tax occasionally resolves to 0.00 for single-line carts" but it was closed as "cannot reproduce."
