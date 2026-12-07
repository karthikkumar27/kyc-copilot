"""INV-20: re-ingest replaces chunks in one transaction, a failed run rolls back, uploads dedup
by SHA-256 per tenant. Storage, PII and embeddings are mocked; Postgres is real."""

from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest
from sqlalchemy import event, select, text, update
from sqlalchemy.engine import Engine
from sqlalchemy.exc import DBAPIError, IntegrityError

from app.db.models import Document
from app.db.session import get_sessionmaker
from app.rag import ingest as mod

from .conftest import add_document, new_tenant, run, vec

SOP = b"# Liveness\n\nRetake the selfie in good light.\n\n# Documents\n\nUse a valid MyKad."
ROLES = ["supervisor", "admin"]


@pytest.fixture(autouse=True)
def mocked_providers(monkeypatch):
    monkeypatch.setattr(mod, "get_storage", lambda: SimpleNamespace(get=AsyncMock(return_value=SOP)))
    monkeypatch.setattr(mod, "get_pii", lambda: SimpleNamespace(redact=AsyncMock(side_effect=lambda t: t)))
    monkeypatch.setattr(mod, "embed_texts", AsyncMock(side_effect=lambda ts: [vec(0)] * len(ts)))


async def create(tenant):
    async with get_sessionmaker()() as s:
        doc_id = await add_document(s, tenant, ROLES)
        await s.commit()
    return doc_id


async def requeue(doc_id):
    async with get_sessionmaker()() as s:
        await s.execute(update(Document).where(Document.id == doc_id).values(status="queued"))
        await s.commit()


async def state(doc_id):
    async with get_sessionmaker()() as s:
        doc = (await s.execute(select(Document).where(Document.id == doc_id))).scalar_one()
        rows = (await s.execute(text(
            "SELECT id, chunk_index, tenant_id, allowed_roles FROM chunks WHERE document_id = :d"
        ), {"d": doc_id})).all()
    return doc.status, doc.chunk_count, doc.error, rows


def test_reingest_replaces_chunks_without_duplicates():
    async def body():
        tenant = new_tenant()
        doc_id = await create(tenant)
        await mod.ingest_document(str(doc_id))
        first = await state(doc_id)
        await requeue(doc_id)
        await mod.ingest_document(str(doc_id))
        return tenant, first, await state(doc_id)

    tenant, (status1, count1, _, rows1), (status2, count2, _, rows2) = run(body())
    assert status1 == status2 == "ready"
    assert count1 == count2 == len(rows1) == len(rows2) > 0
    assert sorted(r.chunk_index for r in rows2) == list(range(count2))
    assert {r.id for r in rows1}.isdisjoint(r.id for r in rows2)  # replaced, not appended
    assert all(r.tenant_id == tenant and r.allowed_roles == ROLES for r in rows2)


def test_ready_document_is_skipped():
    async def body():
        doc_id = await create(new_tenant())
        await mod.ingest_document(str(doc_id))
        first = await state(doc_id)
        await mod.ingest_document(str(doc_id))  # still ready: no work, same chunks
        return first, await state(doc_id)

    first, second = run(body())
    assert {r.id for r in first[3]} == {r.id for r in second[3]}


def test_failed_reingest_rolls_back_to_previous_chunks(monkeypatch):
    async def body():
        doc_id = await create(new_tenant())
        await mod.ingest_document(str(doc_id))
        before = await state(doc_id)
        await requeue(doc_id)
        # Wrong-length vectors make Postgres reject the INSERT, which runs after the DELETE.
        monkeypatch.setattr(mod, "embed_texts", AsyncMock(side_effect=lambda ts: [[0.0] * 3] * len(ts)))
        sent = []

        def record(conn, cursor, statement, *_):
            sent.append(statement)

        event.listen(Engine, "before_cursor_execute", record)
        try:
            with pytest.raises(DBAPIError, match="expected 1536 dimensions") as failure:
                await mod.ingest_document(str(doc_id))
        finally:
            event.remove(Engine, "before_cursor_execute", record)
        return before, await state(doc_id), sent, failure.value.statement

    (_, _, _, rows_before), (status, _, error, rows_after), sent, failed_sql = run(body())
    deletes = [i for i, sql in enumerate(sent) if sql.startswith("DELETE FROM chunks")]
    inserts = [i for i, sql in enumerate(sent) if sql.lstrip().startswith("INSERT INTO chunks")]
    assert "INSERT INTO chunks" in failed_sql
    assert deletes and inserts and deletes[-1] < inserts[-1]  # the destructive DELETE did run
    assert status == "failed" and "expected 1536 dimensions" in error and len(error) <= 2000
    assert {r.id for r in rows_after} == {r.id for r in rows_before}  # ...and was rolled back


def test_document_with_no_text_fails_and_stores_no_chunks(monkeypatch):
    monkeypatch.setattr(mod, "get_storage", lambda: SimpleNamespace(get=AsyncMock(return_value=b"  ")))

    async def body():
        doc_id = await create(new_tenant())
        with pytest.raises(ValueError):
            await mod.ingest_document(str(doc_id))
        return await state(doc_id)

    status, _, error, rows = run(body())
    assert status == "failed" and "No text" in error and rows == []


def test_same_hash_is_unique_per_tenant_only():
    async def body():
        a, b = new_tenant(), new_tenant()
        async with get_sessionmaker()() as s:
            await add_document(s, a, ROLES, content_hash="f" * 64)
            await add_document(s, b, ROLES, content_hash="f" * 64)  # other tenant: allowed
            await s.commit()
            with pytest.raises(IntegrityError):
                await add_document(s, a, ROLES, content_hash="f" * 64)

    run(body())
