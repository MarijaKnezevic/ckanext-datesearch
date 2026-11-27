# ckanext-datesearch

Adds a date-range filter to the sidebar of the CKAN dataset search page. Picking a
range adds `ext_startdate` / `ext_enddate` to the search, and the plugin turns them
into a Solr filter on the `begin_collection_date` and `end_collection_date` dataset
fields: a dataset matches when its collection period overlaps the selected range.

The date picker is [daterangepicker](https://www.daterangepicker.com/) 3.1 with
moment.js 2.29.4.

## Requirements

| CKAN version | Compatible |
| ------------ | ---------- |
| 2.11         | yes        |
| 2.12         | yes        |

Python 3.10 or later.

Your datasets need `begin_collection_date` and `end_collection_date` indexed in Solr
as date fields (for example through ckanext-scheming). Datasets with neither field
never match a date filter.

## Installation

1. Activate your CKAN virtual environment and install the extension:

       pip install -e .

2. Add `datesearch` to `ckan.plugins` in your CKAN config file.

3. Restart CKAN.

## Translations

To update the message catalog after changing strings:

    python setup.py extract_messages
    python setup.py update_catalog -l de
    python setup.py compile_catalog
