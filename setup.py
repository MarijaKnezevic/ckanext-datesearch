from setuptools import setup

# Project metadata lives in pyproject.toml. setup.py only remains for the
# Babel message extractors used by `python setup.py extract_messages`.
setup(
    message_extractors={
        "ckanext": [
            ("**.py", "python", None),
            ("**.js", "javascript", None),
            ("**/templates/**.html", "ckan", None),
        ],
    },
)
