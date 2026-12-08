from sbapi.core.models import Character
from sbapi.core.repositories import CharacterRepository


def test_get_character_by_name_ignores_case_and_whitespace(session, character):
    repo = CharacterRepository(session)
    assert repo.get_character_by_name("  lone starr ") is character
    assert repo.get_character_by_name("Barf") is None


def test_list_all_orders_by_id(session, character):
    repo = CharacterRepository(session)
    barf = Character(character_name="Barf")
    repo.create_character(barf)
    session.commit()
    assert repo.list_all() == [character, barf]


def test_list_character_by_name_and_id_paginate(session, character):
    repo = CharacterRepository(session)
    barf = Character(character_name="Barf")
    repo.create_character(barf)
    session.commit()
    assert repo.list_character_by_name() == [barf, character]
    assert repo.list_character_by_id(limit=1, offset=1) == [barf]
