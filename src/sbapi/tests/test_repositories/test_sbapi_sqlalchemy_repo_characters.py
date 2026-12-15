from sbapi.core.repositories import CharacterRepository


def test_get_character_by_name_ignores_case_and_whitespace(session, character):
    repo = CharacterRepository(session)
    assert repo.get_character_by_name("  lone starr ") is character
    assert repo.get_character_by_name("Barf") is None


def test_list_all_orders_by_id(session, character):
    repo = CharacterRepository(session)
    barf = repo.create_character("Barf")
    session.commit()
    assert repo.list_all() == [character, barf]


def test_list_character_by_name_and_id_paginate(session, character):
    repo = CharacterRepository(session)
    barf = repo.create_character("Barf")
    session.commit()
    assert repo.list_character_by_name() == [barf, character]
    assert repo.list_character_by_id(limit=1, offset=1) == [barf]


def test_create_update_delete_character(session, character, planet, quote):
    repo = CharacterRepository(session)
    created = repo.create_character("  Dark Helmet ", species="Human")
    session.commit()
    assert created.id is not None
    assert created.character_name == "Dark Helmet"
    assert created.species == "Human"

    updated = repo.update_character_by_id(created.id, homeworld_id=planet.id)
    session.commit()
    assert updated is created
    assert created.homeworld_id == planet.id
    assert created.species == "Human"  # untouched fields are kept
    assert repo.update_character_by_id(9999, species="x") is None

    quote.character_id = character.id
    session.commit()
    assert repo.delete_character_by_id(character.id) is character
    session.commit()
    session.refresh(quote)
    assert repo.get_character_by_id(character.id) is None
    assert quote.character_id is None  # ON DELETE SET NULL
    assert repo.delete_character_by_id(9999) is None
