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
