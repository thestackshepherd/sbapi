from types import SimpleNamespace

from sqlalchemy.orm import Session

from sbapi.core.services import CharacterService


def test_list_characters_returns_rows_usable_after_session_closes(engine, character):
    db = SimpleNamespace(get_session=lambda: Session(engine))
    characters = CharacterService(db).list_characters()
    assert [c.character_name for c in characters] == ["Lone Starr"]
