from sbapi.core.models import Item
from sbapi.core.repositories import ItemRepository


def _add(session, name):
    row = Item(item_name=name, item_type="other")
    session.add(row)
    session.commit()
    return row


def test_get_item_by_id(session, item):
    repo = ItemRepository(session)
    assert repo.get_item_by_id(item.id) is item
    assert repo.get_item_by_id(9999) is None


def test_get_item_by_name_ignores_case_and_whitespace(session, item):
    repo = ItemRepository(session)
    assert repo.get_item_by_name("  the schwartz ") is item
    assert repo.get_item_by_name("Nope") is None


def test_list_item_by_name_and_id_paginate(session, item):
    repo = ItemRepository(session)
    a = _add(session, "AAA")
    z = _add(session, "ZZZ")
    assert repo.list_item_by_name() == [a, item, z]
    assert repo.list_item_by_name(limit=1, offset=1) == [item]
    assert repo.list_item_by_id() == [item, a, z]
    assert repo.list_item_by_id(limit=2, offset=2) == [z]
    assert repo.list_item_by_id(offset=10) == []


def test_create_update_delete_item(session, item, character):
    from sbapi.core.models import Trivia

    repo = ItemRepository(session)
    created = repo.create_item("  Ring ", "artifact", owner_character_id=character.id)
    session.commit()
    assert created.id is not None
    assert created.item_name == "Ring"
    assert created.item_type == "artifact"

    updated = repo.update_item_by_id(created.id, item_type="other")
    session.commit()
    assert updated is created
    assert created.item_type == "other"
    assert created.owner_character_id == character.id  # untouched fields are kept
    assert repo.update_item_by_id(9999, item_type="other") is None

    session.add(Trivia(trivia_text="t", item_id=item.id))
    session.commit()
    assert repo.delete_item_by_id(item.id) is item
    session.commit()
    assert repo.get_item_by_id(item.id) is None
    assert session.query(Trivia).count() == 0  # ON DELETE CASCADE
    assert repo.delete_item_by_id(9999) is None
