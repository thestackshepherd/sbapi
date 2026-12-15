from sbapi.core.models import Citation, Trivia
from sbapi.core.repositories import CitationRepository, TriviaRepository


def test_trivia_get_by_id_and_list(session, character, planet):
    first = Trivia(trivia_text="first", character_id=character.id)
    second = Trivia(trivia_text="second", planet_id=planet.id)
    session.add_all([first, second])
    session.commit()
    repo = TriviaRepository(session)
    assert repo.get_trivia_by_id(first.id) is first
    assert repo.get_trivia_by_id(9999) is None
    assert repo.list_trivia_by_id() == [first, second]
    assert repo.list_trivia_by_id(limit=1, offset=1) == [second]


def test_citation_get_by_id_and_list(session, character, quote):
    first = Citation(citation_number=1, source_text="a", character_id=character.id)
    second = Citation(citation_number=2, source_text="b", quote_id=quote.id)
    session.add_all([first, second])
    session.commit()
    repo = CitationRepository(session)
    assert repo.get_citation_by_id(first.id) is first
    assert repo.get_citation_by_id(9999) is None
    assert repo.list_citation_by_id() == [first, second]
    assert repo.list_citation_by_id(limit=1, offset=1) == [second]


def test_create_update_delete_trivia(session, character, planet):
    import pytest
    from sqlalchemy.exc import IntegrityError

    repo = TriviaRepository(session)
    created = repo.create_trivia("first", character_id=character.id)
    session.commit()
    assert created.id is not None
    assert created.trivia_kind == "trivia"  # database default

    updated = repo.update_trivia_by_id(created.id, trivia_kind="behind_the_scenes")
    session.commit()
    assert updated is created
    assert created.trivia_kind == "behind_the_scenes"
    assert created.trivia_text == "first"  # untouched fields are kept
    assert repo.update_trivia_by_id(9999, trivia_text="x") is None

    assert repo.delete_trivia_by_id(created.id) is created
    session.commit()
    assert repo.get_trivia_by_id(created.id) is None
    assert repo.delete_trivia_by_id(9999) is None

    repo.create_trivia("two subjects", character_id=character.id, planet_id=planet.id)
    with pytest.raises(IntegrityError):
        session.commit()


def test_create_update_delete_citation(session, character, planet):
    import pytest
    from sqlalchemy.exc import IntegrityError

    repo = CitationRepository(session)
    created = repo.create_citation(1, "source", character_id=character.id)
    session.commit()
    assert created.id is not None

    updated = repo.update_citation_by_id(created.id, citation_number=2)
    session.commit()
    assert updated is created
    assert created.citation_number == 2
    assert created.source_text == "source"  # untouched fields are kept
    assert repo.update_citation_by_id(9999, citation_number=3) is None

    assert repo.delete_citation_by_id(created.id) is created
    session.commit()
    assert repo.get_citation_by_id(created.id) is None
    assert repo.delete_citation_by_id(9999) is None

    repo.create_citation(3, "no subject")
    with pytest.raises(IntegrityError):
        session.commit()
