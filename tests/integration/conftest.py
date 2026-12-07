"""Real Postgres + pgvector integration tests (guardrails INV-02, INV-13, INV-20).

Set TEST_DATABASE_URL (postgresql+asyncpg://...) to a throwaway database: the migrations run
there and audit rows written by these tests can never be deleted. Without it the tests skip,
except in CI, where they fail.
"""

import asyncio
import os
import subprocess
import sys
import uuid

import pytest

from app.config import get_settings
from app.db.models import Document
from app.db.session import dispose_engine
from app.llm import to_pgvector
from app.rag.ingest import INSERT_CHUNK

URL = os.environ.get("TEST_DATABASE_URL")


@pytest.fixture(scope="session", autouse=True)
def migrated_database():
    if not URL:
        if os.environ.get("CI"):
            pytest.fail("TEST_DATABASE_URL is required in CI")
        pytest.skip("set TEST_DATABASE_URL to run the Postgres integration tests")
    os.environ["DATABASE_URL"] = URL
    get_settings.cache_clear()
    subprocess.run([sys.executable, "-m", "alembic", "upgrade", "head"], check=True)


def run(coro):
    """Run one test body on a fresh loop; the pooled engine must not outlive it."""
    async def body():
        try:
            return await coro
        finally:
            await dispose_engine()
    return asyncio.run(body())


def new_tenant() -> str:
    return f"t-{uuid.uuid4().hex[:12]}"  # isolates each test without deleting rows


def vec(hot: int) -> list[float]:
    v = [0.0] * get_settings().embedding_dim
    v[hot] = 1.0
    return v


async def add_document(session, tenant: str, roles: list[str], *, content_hash: str | None = None,
                       chunks: list[tuple[str, list[float]]] = ()) -> uuid.UUID:
    doc = Document(tenant_id=tenant, filename="SOP-TEST.md", mime_type="text/markdown",
                   content_hash=content_hash or uuid.uuid4().hex, storage_uri="mem://sop",
                   allowed_roles=roles, created_by="test")
    session.add(doc)
    await session.flush()
    for i, (content, vector) in enumerate(chunks):
        await session.execute(INSERT_CHUNK, {
            "document_id": doc.id, "tenant_id": tenant, "chunk_index": i, "page": 1,
            "section": "", "content": content, "embedding": to_pgvector(vector),
            "embedding_model": "test", "allowed_roles": roles})
    return doc.id
