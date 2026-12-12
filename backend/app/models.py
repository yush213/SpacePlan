"""Database tables, matching the Week 2 schema (11 tables).

Notes:
- Every table has a UUID primary key called id.
- All sizes are whole centimetres (integers).
- The Week 2 document says JSONB (PostgreSQL). Here we use JSON, which works on
  SQLite for development and becomes a JSON column on PostgreSQL.
"""
import uuid
from datetime import datetime, timezone

from sqlalchemy import (
    JSON,
    Boolean,
    CheckConstraint,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    Numeric,
    SmallInteger,
    String,
    Text,
    UniqueConstraint,
    Uuid,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


def now():
    return datetime.now(timezone.utc)


def new_id():
    return uuid.uuid4()


# ---------------------------------------------------------------- users
class User(Base):
    """One row per account. Guests have is_guest = true (deleted after 24 h)."""

    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_id)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str | None] = mapped_column(String(255), unique=True, nullable=True)
    password_hash: Mapped[str | None] = mapped_column(String(255), nullable=True)
    is_guest: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=now, nullable=False)

    rooms: Mapped[list["Room"]] = relationship(back_populates="user")
    designs: Mapped[list["Design"]] = relationship(back_populates="user")


# ---------------------------------------------------------------- rooms
class Room(Base):
    """The room the user is planning (Room setup screen)."""

    __tablename__ = "rooms"
    __table_args__ = (
        CheckConstraint("length_cm > 0", name="ck_rooms_length"),
        CheckConstraint("width_cm > 0", name="ck_rooms_width"),
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_id)
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    length_cm: Mapped[int] = mapped_column(Integer, nullable=False)
    width_cm: Mapped[int] = mapped_column(Integer, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=now, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=now, onupdate=now, nullable=False)

    user: Mapped[User] = relationship(back_populates="rooms")
    features: Mapped[list["RoomFeature"]] = relationship(back_populates="room", cascade="all, delete-orphan")
    furniture: Mapped[list["RoomFurniture"]] = relationship(back_populates="room", cascade="all, delete-orphan")
    preferences: Mapped[list["Preference"]] = relationship(back_populates="room", cascade="all, delete-orphan")
    layouts: Mapped[list["Layout"]] = relationship(back_populates="room", cascade="all, delete-orphan")


# ---------------------------------------------------------------- room_features
class RoomFeature(Base):
    """Doors, windows and fixed obstacles such as a radiator."""

    __tablename__ = "room_features"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_id)
    room_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("rooms.id", ondelete="CASCADE"), nullable=False)
    type: Mapped[str] = mapped_column(Enum("door", "window", "obstacle", name="feature_type"), nullable=False)
    wall: Mapped[str] = mapped_column(Enum("N", "E", "S", "W", name="wall_side"), nullable=False)
    offset_cm: Mapped[int] = mapped_column(Integer, nullable=False)  # from the wall's start corner
    width_cm: Mapped[int] = mapped_column(Integer, nullable=False)  # along the wall
    depth_cm: Mapped[int] = mapped_column(Integer, default=0, nullable=False)  # obstacles only
    swing: Mapped[str | None] = mapped_column(Enum("in_left", "in_right", name="door_swing"), nullable=True)
    label: Mapped[str | None] = mapped_column(String(50), nullable=True)

    room: Mapped[Room] = relationship(back_populates="features")


# ---------------------------------------------------------------- furniture_catalogue
class FurnitureCatalogue(Base):
    """Fixed list of furniture types, filled in by the developer."""

    __tablename__ = "furniture_catalogue"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_id)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    category: Mapped[str] = mapped_column(String(30), nullable=False)  # bed, desk, seating, storage...
    default_width_cm: Mapped[int] = mapped_column(Integer, nullable=False)
    default_depth_cm: Mapped[int] = mapped_column(Integer, nullable=False)
    is_tall: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    wall_default: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)


# ---------------------------------------------------------------- room_furniture
class RoomFurniture(Base):
    """Furniture the user picked for one room, with their own sizes."""

    __tablename__ = "room_furniture"
    __table_args__ = (
        CheckConstraint("width_cm > 0", name="ck_room_furniture_width"),
        CheckConstraint("depth_cm > 0", name="ck_room_furniture_depth"),
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_id)
    room_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("rooms.id", ondelete="CASCADE"), nullable=False)
    catalogue_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("furniture_catalogue.id"), nullable=False)
    label: Mapped[str] = mapped_column(String(50), nullable=False)
    width_cm: Mapped[int] = mapped_column(Integer, nullable=False)
    depth_cm: Mapped[int] = mapped_column(Integer, nullable=False)
    can_rotate: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    against_wall: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    room: Mapped[Room] = relationship(back_populates="furniture")
    catalogue_item: Mapped[FurnitureCatalogue] = relationship()


# ---------------------------------------------------------------- rules
class Rule(Base):
    """Every hard and soft rule the layout engine knows. Filled in by the developer."""

    __tablename__ = "rules"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_id)
    code: Mapped[str] = mapped_column(String(40), unique=True, nullable=False)  # e.g. min_walkway, near
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    kind: Mapped[str] = mapped_column(Enum("hard", "soft", name="rule_kind"), nullable=False)
    default_value: Mapped[float | None] = mapped_column(Numeric, nullable=True)
    default_weight: Mapped[float | None] = mapped_column(Numeric(3, 2), nullable=True)  # soft rules, 0 to 1
    params_schema: Mapped[dict] = mapped_column(JSON, nullable=False)


# ---------------------------------------------------------------- preference_requests
class PreferenceRequest(Base):
    """One row each time the user clicks "Interpret request" (sent to the LLM)."""

    __tablename__ = "preference_requests"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_id)
    room_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("rooms.id"), nullable=False)
    input_text: Mapped[str] = mapped_column(Text, nullable=False)
    llm_output: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    schema_valid: Mapped[bool] = mapped_column(Boolean, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=now, nullable=False)


# ---------------------------------------------------------------- preferences
class Preference(Base):
    """Confirmed soft rules for a room, from the LLM or from the sliders."""

    __tablename__ = "preferences"
    __table_args__ = (CheckConstraint("weight >= 0 AND weight <= 1", name="ck_preferences_weight"),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_id)
    room_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("rooms.id", ondelete="CASCADE"), nullable=False)
    rule_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("rules.id"), nullable=False)  # must be a soft rule
    request_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("preference_requests.id"), nullable=True)
    params: Mapped[dict] = mapped_column(JSON, nullable=False)  # e.g. {"a": "desk", "b": "window"}
    weight: Mapped[float] = mapped_column(Numeric(3, 2), nullable=False)
    source: Mapped[str] = mapped_column(Enum("llm", "manual", name="preference_source"), nullable=False)

    room: Mapped[Room] = relationship(back_populates="preferences")
    rule: Mapped[Rule] = relationship()


# ---------------------------------------------------------------- layouts
class Layout(Base):
    """One generated (or edited) arrangement of the room's furniture."""

    __tablename__ = "layouts"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_id)
    room_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("rooms.id", ondelete="CASCADE"), nullable=False)
    rank: Mapped[int | None] = mapped_column(SmallInteger, nullable=True)  # 1, 2 or 3 on the results screen
    profile: Mapped[str] = mapped_column(String(40), nullable=False)
    source: Mapped[str] = mapped_column(Enum("generated", "edited", name="layout_source"), nullable=False)
    total_score: Mapped[float] = mapped_column(Numeric(5, 2), nullable=False)  # 0 to 100
    score_breakdown: Mapped[dict] = mapped_column(JSON, nullable=False)
    is_valid: Mapped[bool] = mapped_column(Boolean, nullable=False)  # all hard rules passed
    min_walkway_cm: Mapped[int] = mapped_column(Integer, nullable=False)
    free_area_m2: Mapped[float] = mapped_column(Numeric(5, 2), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=now, nullable=False)

    room: Mapped[Room] = relationship(back_populates="layouts")
    items: Mapped[list["LayoutItem"]] = relationship(back_populates="layout", cascade="all, delete-orphan")


# ---------------------------------------------------------------- layout_items
class LayoutItem(Base):
    """Where each piece of furniture sits in one layout."""

    __tablename__ = "layout_items"
    __table_args__ = (
        UniqueConstraint("layout_id", "room_furniture_id", name="uq_layout_item"),
        CheckConstraint("rotation_deg IN (0, 90, 180, 270)", name="ck_layout_items_rotation"),
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_id)
    layout_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("layouts.id", ondelete="CASCADE"), nullable=False)
    room_furniture_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("room_furniture.id"), nullable=False)
    x_cm: Mapped[int] = mapped_column(Integer, nullable=False)  # from the west wall
    y_cm: Mapped[int] = mapped_column(Integer, nullable=False)  # from the north wall
    rotation_deg: Mapped[int] = mapped_column(SmallInteger, default=0, nullable=False)

    layout: Mapped[Layout] = relationship(back_populates="items")
    furniture: Mapped[RoomFurniture] = relationship()


# ---------------------------------------------------------------- designs
class Design(Base):
    """A layout a registered user saved under a name (My designs screen)."""

    __tablename__ = "designs"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=new_id)
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    layout_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("layouts.id"), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    thumbnail_url: Mapped[str | None] = mapped_column(String(255), nullable=True)
    saved_at: Mapped[datetime] = mapped_column(DateTime, default=now, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=now, onupdate=now, nullable=False)

    user: Mapped[User] = relationship(back_populates="designs")
    layout: Mapped[Layout] = relationship()
