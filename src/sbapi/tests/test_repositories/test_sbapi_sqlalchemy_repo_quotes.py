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
