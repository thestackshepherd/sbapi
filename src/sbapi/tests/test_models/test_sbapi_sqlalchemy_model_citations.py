"""Tests for the Citation model."""

import pytest
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from sbapi.core.models import Citation

# FK column -> fixture that provides a row of that entity
CITATION_TARGETS = [
    ("character_id", "character"),
    ("planet_id", "planet"),
    ("vehicle_id", "vehicle"),
    ("item_id", "item"),
    ("actor_id", "actor"),
    ("quote_id", "quote"),
]


def _citation(**target) -> Citation:
    return Citation(citation_number=1, source_text="Spaceballs (1987 film)", **target)


class TestCitation:
    def test_table_definition(self):
        table = Citation.__table__
        assert table.name == "citations"
        assert table.c.citation_number.nullable is False
        assert table.c.source_text.nullable is False
        assert table.c.source_url.nullable is True
        index_names = {index.name for index in table.indexes}
        assert {f"idx_citations_{fk}" for fk, _ in CITATION_TARGETS} == index_names

    @pytest.mark.parametrize(("fk", "fixture"), CITATION_TARGETS)
    def test_attaches_to_each_entity_type(self, session, request, fk, fixture):
        entity = request.getfixturevalue(fixture)
        session.add(_citation(**{fk: entity.id}))
        session.commit()
        assert getattr(session.scalar(select(Citation)), fk) == entity.id

    def test_persists_source_url(self, session, character):
        session.add(
            _citation(
                character_id=character.id,
                source_url="https://spaceballs.fandom.com/wiki/Lone_Starr",
            )
        )
        session.commit()
        assert session.scalar(select(Citation)).source_url.endswith("Lone_Starr")

    def test_source_text_is_required(self, session, character):
        session.add(Citation(citation_number=1, character_id=character.id))
        with pytest.raises(IntegrityError):
            session.commit()

    def test_citation_number_is_required(self, session, character):
        session.add(Citation(source_text="Spaceballs", character_id=character.id))
        with pytest.raises(IntegrityError):
            session.commit()

    def test_must_name_an_entity(self, session):
        session.add(_citation())
        with pytest.raises(IntegrityError):
            session.commit()

    def test_cannot_name_two_entities(self, session, character, quote):
        session.add(_citation(character_id=character.id, quote_id=quote.id))
        with pytest.raises(IntegrityError):
            session.commit()

    def test_entity_must_exist(self, session):
        session.add(_citation(quote_id=9999))
        with pytest.raises(IntegrityError):
            session.commit()

    @pytest.mark.parametrize(("fk", "fixture"), CITATION_TARGETS)
    def test_deleting_the_entity_deletes_its_citations(
        self, session, request, fk, fixture
    ):
        entity = request.getfixturevalue(fixture)
        session.add(_citation(**{fk: entity.id}))
        session.commit()

        session.delete(entity)
        session.commit()

        assert session.scalars(select(Citation)).all() == []
