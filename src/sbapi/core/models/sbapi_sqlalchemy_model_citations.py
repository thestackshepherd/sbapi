"""Citations table shared by every entity.

Each row points at exactly one entity: one nullable FK per entity type, with a
CHECK that exactly one is set.
"""

from sqlalchemy import CheckConstraint, ForeignKey, Index, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from sbapi.core.models.sbapi_sqlalchemy_model_base import Base


class Citation(Base):
    """citations database table model (numbered sources backing an entity's data)"""

    __tablename__ = "citations"
    __table_args__ = (
        CheckConstraint(
            "num_nonnulls(character_id, planet_id, vehicle_id, "
            "item_id, actor_id, quote_id) = 1"
        ),
        Index("idx_citations_character_id", "character_id"),
        Index("idx_citations_planet_id", "planet_id"),
        Index("idx_citations_vehicle_id", "vehicle_id"),
        Index("idx_citations_item_id", "item_id"),
        Index("idx_citations_actor_id", "actor_id"),
        Index("idx_citations_quote_id", "quote_id"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    citation_number: Mapped[int] = mapped_column(Integer)
    source_text: Mapped[str] = mapped_column(Text)
    source_url: Mapped[str | None] = mapped_column(String(2048))
    character_id: Mapped[int | None] = mapped_column(
        ForeignKey("characters.id", ondelete="CASCADE")
    )
    planet_id: Mapped[int | None] = mapped_column(
        ForeignKey("planets.id", ondelete="CASCADE")
    )
    vehicle_id: Mapped[int | None] = mapped_column(
        ForeignKey("vehicles.id", ondelete="CASCADE")
    )
    item_id: Mapped[int | None] = mapped_column(
        ForeignKey("items.id", ondelete="CASCADE")
    )
    actor_id: Mapped[int | None] = mapped_column(
        ForeignKey("actors.id", ondelete="CASCADE")
    )
    quote_id: Mapped[int | None] = mapped_column(
        ForeignKey("quotes.id", ondelete="CASCADE")
    )
