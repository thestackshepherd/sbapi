from sbapi.core.models import Actor
from sbapi.core.repositories import ActorRepository, CharacterActorRepository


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


def test_create_update_delete_actor(session, actor):
    repo = ActorRepository(session)
    created = repo.create_actor("  John Candy ")
    session.commit()
    assert created.id is not None
    assert created.actor_name == "John Candy"

    updated = repo.update_actor_by_id(actor.id, "  Mel Brooks ")
    session.commit()
    assert updated is actor
    assert actor.actor_name == "Mel Brooks"
    assert repo.update_actor_by_id(9999, "Nope") is None

    assert repo.delete_actor_by_id(created.id) is created
    session.commit()
    assert repo.get_actor_by_id(created.id) is None
    assert repo.delete_actor_by_id(9999) is None


def test_create_and_get_character_actor(session, actor, character):
    repo = CharacterActorRepository(session)
    link = repo.create_character_actor(character.id, actor.id, credit_type="live_action")
    session.commit()
    assert repo.get_character_actor_by_id(link.id) is link
    assert (link.character_id, link.actor_id) == (character.id, actor.id)
    assert link.credit_type == "live_action"
    assert repo.get_character_actor_by_id(9999) is None


def test_list_character_actor_by_id_paginates(session, actor, character):
    repo = CharacterActorRepository(session)
    other = _add(session, "Mel Brooks")
    first = repo.create_character_actor(character.id, actor.id)
    session.commit()
    second = repo.create_character_actor(character.id, other.id)
    session.commit()
    assert repo.list_character_actor_by_id() == [first, second]
    assert repo.list_character_actor_by_id(limit=1, offset=1) == [second]


def test_update_character_actor_changes_only_passed_fields(session, actor, character):
    repo = CharacterActorRepository(session)
    link = repo.create_character_actor(character.id, actor.id, credit_type="live_action")
    session.commit()
    assert repo.update_character_actor_by_id(link.id, notes="lead role") is link
    session.commit()
    assert link.notes == "lead role"
    assert link.credit_type == "live_action"
    assert repo.update_character_actor_by_id(9999, notes="x") is None


def test_delete_character_actor_keeps_actor_and_character(session, actor, character):
    repo = CharacterActorRepository(session)
    link = repo.create_character_actor(character.id, actor.id)
    session.commit()
    link_id = link.id
    assert repo.delete_character_actor_by_id(link_id) is link
    session.commit()
    assert repo.get_character_actor_by_id(link_id) is None
    assert session.get(Actor, actor.id) is actor
    assert repo.delete_character_actor_by_id(9999) is None
