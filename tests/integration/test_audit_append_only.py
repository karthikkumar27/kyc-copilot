"""INV-13: the database rejects UPDATE and DELETE on audit_log."""

import pytest
from sqlalchemy import text
from sqlalchemy.exc import DBAPIError

from app.db.audit import write_audit
from app.db.session import get_sessionmaker

from .conftest import new_tenant, run


def test_audit_rows_can_be_written_but_never_changed():
    async def body():
        tenant = new_tenant()
        async with get_sessionmaker()() as s:
            await write_audit(s, tenant_id=tenant, user_id="u1", role="agent", action="ask",
                              detail={"retrieved_chunk_ids": []})
            for stmt in ("UPDATE audit_log SET action = 'edited' WHERE tenant_id = :t",
                         "DELETE FROM audit_log WHERE tenant_id = :t"):
                with pytest.raises(DBAPIError, match="append-only"):
                    await s.execute(text(stmt), {"t": tenant})
                await s.rollback()
            return (await s.execute(text("SELECT action, detail FROM audit_log WHERE tenant_id = :t"),
                                    {"t": tenant})).all()

    assert run(body()) == [("ask", {"retrieved_chunk_ids": []})]
