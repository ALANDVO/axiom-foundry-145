"""Diagnostics tests for axiom-foundry-145."""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_healthz():
    resp = client.get("/healthz")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "healthy"
    assert "service" in data


def test_diagnose_returns_structure():
    resp = client.get("/diagnose")
    assert resp.status_code == 200
    data = resp.json()
    assert "python_version" in data
    assert "platform" in data
    assert "packages" in data
    # Check that at least some packages report
    pkg_names = list(data["packages"].keys())
    assert len(pkg_names) > 0


def test_root():
    resp = client.get("/")
    assert resp.status_code == 200
    data = resp.json()
    assert data["name"] == "axiom-foundry-145"
