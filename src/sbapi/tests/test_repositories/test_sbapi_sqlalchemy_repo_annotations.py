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
