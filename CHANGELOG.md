# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [2.0.0] - Unreleased

Support for CKAN 2.11 and 2.12. Requires Python 3.10 or later.

### Breaking changes

- Dropped support for CKAN 2.10 and older.
- The `before_search` hook alias was removed, and only `before_dataset_search` is implemented.
  CKAN 2.11 and later no longer call `before_search`.
- `ckanext` is now a native namespace package. `ckanext/__init__.py`, which used the
  deprecated `pkg_resources.declare_namespace`, was removed. Reinstall the extension
  with `pip install -e .` after upgrading.

### Added

- `pyproject.toml` with the project metadata and the `datesearch` plugin entry point.
- The JavaScript bundle now declares `base/main` as a dependency and is minified with
  `rjsmin`. The CSS bundle uses `cssrewrite`.

### Changed

- The sidebar date widget uses Bootstrap 5 and Font Awesome markup (`input-group`,
  `form-control`, `fa fa-calendar`) instead of Bootstrap 2 classes.
- The date input has an `aria-label`.
- `setup.py` now only holds the Babel message extractor settings.
- The README describes the current extension instead of the original 2013 tutorial.

### Fixed

- **Security:** the `ext_startdate` and `ext_enddate` values were inserted into the Solr
  filter query without checks, which allowed Solr query injection. Values that are not
  valid ISO dates are now ignored.
- The date filter is kept when you run a new keyword search. The hidden date inputs are
  now pre-filled from the URL.
- Duplicate hidden date inputs are no longer added to the search form.
- The "Yesterday" range now covers the whole day, not only the current time of day.
- Searches no longer fail when the search parameters have no `fq` key.
- Removed a reference to a `daterange-query` JavaScript module that does not exist.

### Removed

- Compiled Python 2 `.pyc` files that were committed to the repository.
- Unused JavaScript module code (the `_` argument and `$.proxyAll`).

## [1.1.1] - 2025-01-23

No functional changes since 1.1.0. Theme translations were added and then reverted
before this release.

## [1.1.0] - 2024-10-04

Support for CKAN 2.10.

### Added

- `before_dataset_search`, the CKAN 2.10 name of the search hook. `before_search` stays as
  an alias for it.

### Fixed

- The three date conditions in the Solr filter query are now grouped in parentheses and
  joined with `AND`. Before, the `OR`s could combine with the rest of the filter query and
  match the wrong datasets.

### Removed

- The ckanext-spatial location filter snippet was removed from the dataset search page.

## [1.0.2] - 2023-10-14

### Changed

- Updated daterangepicker to 3.1 and moment.js to 2.29.4, together with the
  daterangepicker CSS.
- The picker opens on the range from `ext_startdate` and `ext_enddate` in the URL, so
  the selected range stays visible after the page reloads.
- The quick-range labels (Today, Yesterday and so on) are no longer translated.

## [1.0.1] - 2023-05-22

### Added

- Translation support (`ITranslation`) with a German translation.
- Translated quick-range labels and "Custom Range" label in the date picker.

### Fixed

- daterangepicker fix for the CKAN JavaScript environment.

## [1.0.0] - 2023-04-28

First release.

### Added

- Date-range picker in the sidebar of the dataset search page, served through CKAN
  webassets.
- Search filter on the `begin_collection_date` and `end_collection_date` fields: a
  dataset matches when its collection period overlaps the selected range.
- ckanext-spatial location filter on the dataset search page.

[2.0.0]: https://github.com/MarijaKnezevic/ckanext-datesearch/compare/1.1.1...HEAD
[1.1.1]: https://github.com/MarijaKnezevic/ckanext-datesearch/compare/1.1.0...1.1.1
[1.1.0]: https://github.com/MarijaKnezevic/ckanext-datesearch/compare/1.0.2...1.1.0
[1.0.2]: https://github.com/MarijaKnezevic/ckanext-datesearch/compare/1.0.1...1.0.2
[1.0.1]: https://github.com/MarijaKnezevic/ckanext-datesearch/compare/1.0.0...1.0.1
[1.0.0]: https://github.com/MarijaKnezevic/ckanext-datesearch/releases/tag/1.0.0
