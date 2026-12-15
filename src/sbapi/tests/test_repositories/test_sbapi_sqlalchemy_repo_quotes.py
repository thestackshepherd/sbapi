from sbapi.core.models import Quote
from sbapi.core.repositories import QuoteRepository


def test_get_quote_by_id(session, quote):
    repo = QuoteRepository(session)
    assert repo.get_quote_by_id(quote.id) is quote
    assert repo.get_quote_by_id(9999) is None


def test_list_quote_by_id_paginates(session, quote):
    repo = QuoteRepository(session)
    second = Quote(quote_text="Say goodbye to your two best friends.")
    session.add(second)
    session.commit()
    assert repo.list_quote_by_id() == [quote, second]
    assert repo.list_quote_by_id(limit=1, offset=1) == [second]


def test_create_update_delete_quote(session, quote, character):
    from sbapi.core.models import Citation

    repo = QuoteRepository(session)
    created = repo.create_quote("Ludicrous speed!", character_id=character.id)
    session.commit()
    assert created.id is not None
    assert created.character_id == character.id

    updated = repo.update_quote_by_id(created.id, source_url="https://example.com")
    session.commit()
    assert updated is created
    assert created.source_url == "https://example.com"
    assert created.quote_text == "Ludicrous speed!"  # untouched fields are kept
    assert repo.update_quote_by_id(9999, quote_text="x") is None

    session.add(Citation(citation_number=1, source_text="s", quote_id=quote.id))
    session.commit()
    assert repo.delete_quote_by_id(quote.id) is quote
    session.commit()
    assert repo.get_quote_by_id(quote.id) is None
    assert session.query(Citation).count() == 0  # ON DELETE CASCADE
    assert repo.delete_quote_by_id(9999) is None
