from sbapi.core.models import Actor
from sbapi.core.repositories import ActorRepository


def _add(session, name):
    row = Actor(actor_name=name)
    session.add(row)
    session.commit()
    return row


def test_get_actor_by_id(session, actor):
    repo = ActorRepository(session)
    assert repo.get_actor_by_id(actor.id) is actor
    assert repo.get_actor_by_id(9999) is None


def test_get_actor_by_name_ignores_case_and_whitespace(session, actor):
    repo = ActorRepository(session)
    assert repo.get_actor_by_name("  bill pullman ") is actor
    assert repo.get_actor_by_name("Nope") is None


def test_list_actor_by_name_and_id_paginate(session, actor):
    repo = ActorRepository(session)
    a = _add(session, "AAA")
    z = _add(session, "ZZZ")
    assert repo.list_actor_by_name() == [a, actor, z]
    assert repo.list_actor_by_name(limit=1, offset=1) == [actor]
    assert repo.list_actor_by_id() == [actor, a, z]
    assert repo.list_actor_by_id(limit=2, offset=2) == [z]
    assert repo.list_actor_by_id(offset=10) == []
