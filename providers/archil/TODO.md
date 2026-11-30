# archil onboarding

Emitted by `make new-provider`; delete entries as they land, then this file.

- [x] Compare one recorded run with list rates and check post-pause and post-delete stability.
      `reported_at_list_price` is true and the label is `reported`; account-rate behavior remains
      unknown, and `final_after_s: 150` remains an unverified default from one run.
- [x] `providers/archil/evidence/`: measurements for each `checks` entry (template in
      template/provider/evidence/check.md).
- [x] `fixtures/best/`: replace the scaffolded evidence with a recorded run, then
      `make update-fixtures`.
- [ ] Price-sheet storage rows (`price_sheet.storage` is `unknown` for all four kinds): Archil
      bills active storage (time-weighted GiB-month) plus archive storage (GB-month), which fits
      neither the disk rate nor the volume row's provisioned size. Needs a decision on how the
      sheet shows two meters.
- [ ] Exact billing start and end edges remain unknown; this run is consistent with whole-minute
      increments but cannot locate either edge or establish the rule for every duration.
