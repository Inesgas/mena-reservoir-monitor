"""Earth Engine connection shared by the scripts: the workflow's federated identity, else a local login."""
import os

import ee
import google.auth

PROJECT = os.environ.get("EE_PROJECT", "mena-drought-risk-mapping")


def connect():
    try:
        creds, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/earthengine",
                                               "https://www.googleapis.com/auth/cloud-platform"])
        ee.Initialize(creds, project=PROJECT)
    except google.auth.exceptions.DefaultCredentialsError:
        ee.Initialize(project=PROJECT)
