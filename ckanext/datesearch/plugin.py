from __future__ import annotations

from datetime import datetime
from typing import Any, Optional

import ckan.plugins as plugins
import ckan.plugins.toolkit as toolkit
from ckan.lib.plugins import DefaultTranslation


def _parse_solr_date(value: Any) -> Optional[str]:
    """Return ``value`` as a Solr date string, or None if it is not a valid date.

    The value comes straight from the query string and is interpolated into
    the Solr filter query, so anything that isn't a plain date is rejected.
    """
    if not isinstance(value, str) or not value:
        return None
    try:
        parsed = datetime.fromisoformat(value.strip().removesuffix("Z"))
    except ValueError:
        return None
    return parsed.strftime("%Y-%m-%dT%H:%M:%SZ")


class DateSearchPlugin(plugins.SingletonPlugin, DefaultTranslation):
    plugins.implements(plugins.ITranslation)
    plugins.implements(plugins.IConfigurer)
    plugins.implements(plugins.IPackageController, inherit=True)

    # IConfigurer

    def update_config(self, config):
        toolkit.add_template_directory(config, "templates")
        toolkit.add_resource("assets", "datesearch")

    # IPackageController

    def before_dataset_search(self, search_params: dict[str, Any]) -> dict[str, Any]:
        extras = search_params.get("extras")
        if not extras:
            # There are no extras in the search params, so do nothing.
            return search_params
        start_date = _parse_solr_date(extras.get("ext_startdate"))
        end_date = _parse_solr_date(extras.get("ext_enddate"))
        if not start_date or not end_date:
            # The user didn't select a valid start and end date, so do nothing.
            return search_params

        # Match datasets whose collection period overlaps the selected range.
        fq = search_params.get("fq", "")
        search_params["fq"] = (
            f"{fq} ((begin_collection_date:[* TO {end_date}] -end_collection_date:[* TO *]) OR "
            f"(-begin_collection_date:[* TO *] AND end_collection_date:[{start_date} TO *]) OR "
            f"(begin_collection_date:[* TO {end_date}] AND end_collection_date:[{start_date} TO *]))"
        ).strip()
        return search_params
