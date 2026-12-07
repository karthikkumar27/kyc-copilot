"""INV-02: tenant and role filters sit inside both retrieval branches, before ranking.

Each restricted chunk is the best possible match for both branches (identical vector and the
exact keyword), so it would rank first if either branch leaked it.
"""

import pytest

from app.db.session import get_sessionmaker
from app.rag.retrieve import hybrid_search

from .conftest import add_document, new_tenant, run, vec

QUERY = "SANCTIONS_SCREENING_HIT"


async def search(session, tenant, roles):
    hits = await hybrid_search(session, tenant_id=tenant, readable_roles=roles, query=QUERY,
                               query_vector=vec(0), k=20, top_n=6)
    return {h.document_id for h in hits}


def test_role_filter_keeps_restricted_chunk_out_of_both_branches():
    async def body():
        tenant = new_tenant()
        async with get_sessionmaker()() as s:
            public = await add_document(s, tenant, ["agent", "supervisor", "admin"],
                                        chunks=[("Retake a blurry IC photo.", vec(1))])
            secret = await add_document(s, tenant, ["supervisor", "admin"],
                                        chunks=[(f"{QUERY} goes to Compliance.", vec(0))])
            await s.commit()
            return (str(public), str(secret), await search(s, tenant, ["agent"]),
                    await search(s, tenant, ["agent", "supervisor"]))

    public, secret, agent_hits, supervisor_hits = run(body())
    assert agent_hits == {public}
    assert secret in supervisor_hits  # control: the query does reach it for a reader


def test_tenant_filter_keeps_other_tenant_out_of_both_branches():
    async def body():
        mine, other = new_tenant(), new_tenant()
        async with get_sessionmaker()() as s:
            own = await add_document(s, mine, ["agent"], chunks=[("Retake the selfie.", vec(1))])
            foreign = await add_document(s, other, ["agent"],
                                         chunks=[(f"{QUERY} goes to Compliance.", vec(0))])
            await s.commit()
            return (str(own), str(foreign), await search(s, mine, ["agent"]),
                    await search(s, other, ["agent"]))

    own, foreign, my_hits, other_hits = run(body())
    assert my_hits == {own}
    assert foreign in other_hits  # control


def test_no_readable_chunks_returns_nothing():
    async def body():
        tenant = new_tenant()
        async with get_sessionmaker()() as s:
            await add_document(s, tenant, ["admin"], chunks=[(QUERY, vec(0))])
            await s.commit()
            return await search(s, tenant, ["agent"])

    assert run(body()) == set()


# Candidate competition: with k=2, three unauthorized chunks outrank the authorized one inside a
# branch. Filtering before LIMIT returns the authorized chunk; filtering after it (or after
# fusion) returns nothing from that branch. Run for both a restricted role and another tenant.

async def add_unauthorized(s, kind, tenant, content, vector):
    if kind == "role":
        return await add_document(s, tenant, ["admin"], chunks=[(content, vector)])
    return await add_document(s, new_tenant(), ["agent"], chunks=[(content, vector)])


async def small_k_search(s, tenant):
    hits = await hybrid_search(s, tenant_id=tenant, readable_roles=["agent"], query=QUERY,
                               query_vector=vec(0), k=2, top_n=6)
    return {h.document_id for h in hits}


@pytest.mark.parametrize("kind", ["role", "tenant"])
def test_vector_branch_filters_before_its_candidate_limit(kind):
    async def body():
        tenant = new_tenant()
        async with get_sessionmaker()() as s:
            for _ in range(3):  # exact vector match, no keyword match
                await add_unauthorized(s, kind, tenant, "Restricted handling note.", vec(0))
            target = await add_document(s, tenant, ["agent"],
                                        chunks=[("Retake the selfie.", vec(1, near=0))])
            await s.commit()
            return str(target), await small_k_search(s, tenant)

    target, hits = run(body())
    assert hits == {target}


@pytest.mark.parametrize("kind", ["role", "tenant"])
def test_keyword_branch_filters_before_its_candidate_limit(kind):
    async def body():
        tenant = new_tenant()
        async with get_sessionmaker()() as s:
            for i in range(3):  # strongest keyword matches, far vectors
                await add_unauthorized(s, kind, tenant, f"{QUERY} {QUERY} {QUERY} restricted.",
                                       vec(10 + i))
            for i in range(2):  # readable decoys fill the vector branch's k=2
                await add_document(s, tenant, ["agent"], chunks=[(f"Decoy {i}.", vec(0))])
            target = await add_document(s, tenant, ["agent"],
                                        chunks=[(f"Escalate {QUERY} to Compliance.", vec(20))])
            await s.commit()
            return str(target), await small_k_search(s, tenant)

    target, hits = run(body())
    assert target in hits  # reachable only through the keyword branch
